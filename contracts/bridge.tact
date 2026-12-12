// SAI 10 Bridge-Contract (ReadyPlayerOneTON-SAI.md, SIDE CHAIN TEIL B + E, JETTONS TEIL E2)
// SAI 10 ist KEIN Jetton, sondern der Contract-Verbund: Bridge + 18 Pairs + 18 LP + Vermietung.
// LOCK auf SAI 0 (niemals burned) -> Mint 1:1 auf TON. Burn auf TON -> Unlock-Event -> SAI 0 gibt frei.
// NUR EINE Side Chain. Bridge ist admin fuer alle SAI 0–9 Jettons, NICHT fuer USDT/GRAM.

message LockEvent {
    queryId: Int as uint64;
    saiK: Int as uint8;
    amount: Int as coins;
    tonAddress: Address;
}

message UnlockEvent {
    queryId: Int as uint64;
    saiK: Int as uint8;
    amount: Int as coins;
    sai0Address: Address;
}

message MintAnMaster {
    queryId: Int as uint64;
    toAddress: Address;
    jettonAmount: Int as coins;
    tonAmount: Int as coins;
}

const SAI_K_MIN: Int = 0;
const SAI_K_MAX: Int = 8;
const MINT_GAS: Int = ton("0.05");
const SIDE_CHAIN_ANZAHL: Int = 1;

contract SaiBridge {
    sai0Bridge: Address;
    jettonMasters: map<Int, Address>;
    saiKVonMaster: map<Address, Int>;
    gelockt: map<Int, Int>;
    bridgeAdmin: Address;

    init(sai0Bridge: Address, bridgeAdmin: Address) {
        self.sai0Bridge = sai0Bridge;
        self.bridgeAdmin = bridgeAdmin;
    }

    get fun getGelockt(saiK: Int): Int? {
        return self.gelockt.get(saiK);
    }

    get fun getMaster(saiK: Int): Address? {
        return self.jettonMasters.get(saiK);
    }

    fun registriereMaster(saiK: Int, master: Address) {
        require(sender() == self.bridgeAdmin, "Registrierung nur durch Bridge-Admin");
        require(saiK >= SAI_K_MIN && saiK <= SAI_K_MAX, "Nur SAI 0–8 gepaart");
        self.jettonMasters.set(saiK, master);
        self.saiKVonMaster.set(master, saiK);
    }

    receive(msg: LockEvent) {
        require(sender() == self.sai0Bridge, "Lock-Events nur von SAI 0");
        require(msg.saiK >= SAI_K_MIN && msg.saiK <= SAI_K_MAX, "Nur SAI 0–8 gepaart (SAI 9/10 nicht)");
        let vorher: Int = self.gelockt.get(msg.saiK) ?? 0;
        self.gelockt.set(msg.saiK, vorher + msg.amount);
        let master: Address? = self.jettonMasters.get(msg.saiK);
        require(master != null, "Master fuer SAI-k nicht registriert");
        send(SendParameters{
            to: master!!,
            value: MINT_GAS,
            body: MintAnMaster{
                queryId: msg.queryId,
                toAddress: msg.tonAddress,
                jettonAmount: msg.amount,
                tonAmount: MINT_GAS,
            }.toCell(),
        });
    }

    receive(msg: JettonBurnNotification) {
        let saiK: Int? = self.saiKVonMaster.get(sender());
        require(saiK != null, "Burn nur von SAI-k-Jetton-Master");
        let vorher: Int = self.gelockt.get(saiK!!) ?? 0;
        require(vorher >= msg.jettonAmount, "Burn groesser als Lock (Abbildung 1:1)");
        self.gelockt.set(saiK, vorher - msg.jettonAmount);
        send(SendParameters{
            to: self.sai0Bridge,
            value: ton("0.05"),
            body: UnlockEvent{
                queryId: msg.queryId,
                saiK: saiK as uint8,
                amount: msg.jettonAmount,
                sai0Address: msg.responseAddress!!,
            }.toCell(),
        });
    }
}
