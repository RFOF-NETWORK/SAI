// SAI-0 Zell-Token — ReadyPlayerOneTON-SAI.md, SAI 0 ROOT TEIL B (Zellen als Speicher auf SAI 0)
// Tact-Entwurf fuer SAI 0 (kein TEP-74); die TON-Sandbox belegt keine native SAI-0-Ausfuehrung.
// ZELL decimals = 44 (kleinste Einheit u = 10^-44). Zellen erschaffen 9 Zellen pro Sperrung,
// Wandlung 12,5% Miete -> ewiges Eigentum, kein Burning.

message ZellErschaffen {
    queryId: Int as uint64;
    vonSperrung: Int as uint256;
}

message ZellWandlung {
    queryId: Int as uint64;
    mieteAnteil: Int as uint256;
    mieter: Address;
}

const ZELL_DECIMALS: Int = 44;
const ZELLEN_PRO_SPERRUNG: Int = 9;
const WANDLUNG_ANTEIL_BP: Int = 1250;
const MAX_ZELL_MENGE: Int = 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;

contract Sai0ZellToken {
    totalSupply: Int = 0;
    admin: Address;
    guthaben: map<Address, Int>;
    wandlungsRest: map<Address, Int>;
    verarbeiteteSperrungen: map<Int, Bool>;
    verarbeiteteWandlungen: map<Int, Bool>;

    init(admin: Address) {
        self.admin = admin;
    }

    get fun getGuthaben(owner: Address): Int? {
        return self.guthaben.get(owner);
    }

    get fun getTotalSupply(): Int {
        return self.totalSupply;
    }

    receive(msg: ZellErschaffen) {
        require(sender() == self.admin, "Zellen-Erschaffung nur durch System (KI/Admin)");
        require(self.verarbeiteteSperrungen.get(msg.queryId) == null, "Sperrung bereits verarbeitet");
        require(msg.vonSperrung > 0, "Sperrung > 0");
        require(msg.vonSperrung <= (MAX_ZELL_MENGE - self.totalSupply) / ZELLEN_PRO_SPERRUNG, "ZELL-Menge zu gross");
        let neu: Int = msg.vonSperrung * ZELLEN_PRO_SPERRUNG;
        self.verarbeiteteSperrungen.set(msg.queryId, true);
        self.totalSupply = self.totalSupply + neu;
        let vorher: Int = 0;
        let vorhanden: Int? = self.guthaben.get(sender());
        if (vorhanden != null) {
            vorher = vorhanden!!;
        }
        self.guthaben.set(sender(), vorher + neu);
    }

    receive(msg: ZellWandlung) {
        require(sender() == self.admin, "Wandlung nur durch System (KI/Admin)");
        require(self.verarbeiteteWandlungen.get(msg.queryId) == null, "Wandlung bereits verarbeitet");
        require(msg.mieteAnteil > 0, "Mietanteil > 0");
        let teiler: Int = 10000 / WANDLUNG_ANTEIL_BP;
        let alterRest: Int = 0;
        let rest: Int? = self.wandlungsRest.get(msg.mieter);
        if (rest != null) {
            alterRest = rest!!;
        }
        let restSumme: Int = msg.mieteAnteil % teiler + alterRest;
        let wandlung: Int = msg.mieteAnteil / teiler + restSumme / teiler;
        require(wandlung <= MAX_ZELL_MENGE - self.totalSupply, "ZELL-Menge zu gross");
        self.verarbeiteteWandlungen.set(msg.queryId, true);
        self.wandlungsRest.set(msg.mieter, restSumme % teiler);
        self.totalSupply = self.totalSupply + wandlung;
        let vorher: Int = 0;
        let vorhanden: Int? = self.guthaben.get(msg.mieter);
        if (vorhanden != null) {
            vorher = vorhanden!!;
        }
        self.guthaben.set(msg.mieter, vorher + wandlung);
    }
}
