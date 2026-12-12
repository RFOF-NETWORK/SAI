// Vermietungs-Contract — ReadyPlayerOneTON-SAI.md, JETTONS TEIL E1 (4. Vermietungs-Contract), SIDE CHAIN TEIL D
// Vermietet Cloud-Speicher an TON-Nutzer. Modi: 100% | 100% | 50/50.
// Stufen: Vermietung (0->2), Remieten (->3), Revermiete (->4). Mietende: Speicher frei, Eigentum ewig.

message Miete {
    queryId: Int as uint64;
    zellen: Int as uint32;
    tage: Int as uint32;
    modus: Int as uint8;
}

message Mietende {
    queryId: Int as uint64;
    mietId: Int as uint32;
}

const MODUS_ALLES_HALTER: Int = 0;
const MODUS_ALLES_MIETER: Int = 1;
const MODUS_50_50: Int = 2;
const MAX_STUFE: Int = 4;
const STUFE_FREI: Int = 0;
const STUFE_VERMIETET: Int = 2;
const STUFE_REMIETET: Int = 3;
const STUFE_REVERMIETET: Int = 4;

struct MietVertrag {
    mieter: Address;
    zellen: Int;
    tage: Int;
    modus: Int;
    stufe: Int;
    aktiv: Bool;
}

contract SaiVermietung {
    halter: Address;
    storageFeeProCellTag: Int as coins;
    mieteProCellTag: Int as coins;
    naechsteMietId: Int as uint32 = 0;
    vertraege: map<Int, MietVertrag>;

    init(halter: Address, storageFeeProCellTag: Int, mieteProCellTag: Int) {
        self.halter = halter;
        self.storageFeeProCellTag = storageFeeProCellTag;
        self.mieteProCellTag = mieteProCellTag;
    }

    get fun getVertrag(mietId: Int): MietVertrag? {
        return self.vertraege.get(mietId);
    }

    fun anteilHalter(modus: Int): Int {
        if (modus == MODUS_ALLES_HALTER) {
            return 10000;
        }
        if (modus == MODUS_ALLES_MIETER) {
            return 0;
        }
        return 5000;
    }

    receive(msg: Miete) {
        require(msg.modus >= MODUS_ALLES_HALTER && msg.modus <= MODUS_50_50, "Modus ungueltig (100|100|50/50)");
        require(msg.zellen > 0 && msg.tage > 0, "Zellen und Tage muessen groesser als 0 sein");
        require(context().value >= self.mieteProCellTag * msg.zellen * msg.tage, "Nachrichtenwert unter Miete");
        let id: Int = self.naechsteMietId;
        self.naechsteMietId = id + 1;
        self.vertraege.set(id, MietVertrag{
            mieter: sender(),
            zellen: msg.zellen,
            tage: msg.tage,
            modus: msg.modus,
            stufe: STUFE_VERMIETET,
            aktiv: true,
        });
    }

    receive(msg: Mietende) {
        let v: MietVertrag? = self.vertraege.get(msg.mietId);
        require(v != null, "Mietvertrag existiert nicht");
        let vertrag: MietVertrag = v!!;
        require(sender() == vertrag.mieter || sender() == self.halter, "Mietende nur durch Halter oder Mieter");
        vertrag.aktiv = false;
        vertrag.stufe = STUFE_FREI;
        self.vertraege.set(msg.mietId, vertrag);
    }
}
