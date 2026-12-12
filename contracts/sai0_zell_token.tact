// SAI-0 Zell-Token — ReadyPlayerOneTON-SAI.md, SAI 0 ROOT TEIL B (Zellen als Speicher auf SAI 0)
// EIGENE Token-Contracts auf SAI 0 (kein TEP-74, keine Bridge, nativ).
// ZELL decimals = 44 (kleinste Einheit u = 10^-44). Zellen erschaffen 9 Zellen pro Sperrung,
// Wandlung 12,5% Miete -> ewiges Eigentum, kein Burning.

message ZellErschaffen {
    queryId: Int as uint64;
    vonSperrung: Int as coins;
}

message ZellWandlung {
    queryId: Int as uint64;
    mieteAnteil: Int as coins;
}

const ZELL_DECIMALS: Int = 44;
const ZELLEN_PRO_SPERRUNG: Int = 9;
const WANDLUNG_ANTEIL_BP: Int = 1250;

contract Sai0ZellToken {
    totalSupply: Int = 0;
    admin: Address;
    guthaben: map<Address, Int>;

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
        require(msg.vonSperrung > 0, "Sperrung > 0");
        let neu: Int = msg.vonSperrung * ZELLEN_PRO_SPERRUNG;
        self.totalSupply = self.totalSupply + neu;
        self.guthaben.set(sender(), (self.guthaben.get(sender()) ?? 0) + neu);
    }

    receive(msg: ZellWandlung) {
        let wandlung: Int = msg.mieteAnteil * WANDLUNG_ANTEIL_BP / 10000;
        require(wandlung > 0, "Wandlung > 0");
        self.totalSupply = self.totalSupply + wandlung;
        self.guthaben.set(sender(), (self.guthaben.get(sender()) ?? 0) + wandlung);
    }
}
