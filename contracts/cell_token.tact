// CELL Token — ReadyPlayerOneTON-SAI.md, CELL TOKEN TEIL A (A2, A3)
// Entwurf mit eigenem Master und Wallets; nicht TEP-74-kompatibel.
// Laut Spec entsprechen 10^9 base units einer Cell; dies beweist keinen Speicher.
// CELL = Nutzungs-Token (Haltung, Vermietung, Anwendung) — wird NICHT mit USDT/GRAM gepaart,
// wird vermietet, nicht getradet. Mint nur durch SAI 10 Bridge (admin), nach Speichererschaftung.

message MintCell {
    queryId: Int as uint64;
    toAddress: Address;
    cellAmount: Int as coins;
}

const CELL_DECIMALS: Int = 9;
const CELL_BASE_UNITS: Int = 1000000000;

contract CellMaster {
    totalSupply: Int as coins = 0;
    admin: Address;
    content: Cell;
    walletCode: Cell;

    init(admin: Address, content: Cell, walletCode: Cell) {
        self.admin = admin;
        self.content = content;
        self.walletCode = walletCode;
    }

    get fun getWalletAddress(owner: Address): Address {
        return contractAddress(initOf CellWallet(owner, myAddress()));
    }

    get fun getTotalSupply(): Int {
        return self.totalSupply;
    }

    receive(msg: MintCell) {
        require(sender() == self.admin, "CELL-Mint nur durch SAI 10 Bridge");
        require(msg.cellAmount > 0, "CELL-Menge muss groesser als 0 sein");
        self.totalSupply = self.totalSupply + msg.cellAmount;
        let walletInit: StateInit = initOf CellWallet(msg.toAddress, myAddress());
        send(SendParameters{
            to: contractAddress(walletInit),
            value: ton("0.05"),
            code: walletInit.code,
            data: walletInit.data,
            body: CellInternalTransfer{
                queryId: msg.queryId,
                cellAmount: msg.cellAmount,
                fromAddress: self.admin,
            }.toCell(),
        });
    }

    bounced(msg: bounced<CellInternalTransfer>) {
        self.totalSupply = self.totalSupply - msg.cellAmount;
    }
}

message CellInternalTransfer {
    queryId: Int as uint64;
    cellAmount: Int as coins;
    fromAddress: Address;
}

message CellTransfer {
    queryId: Int as uint64;
    cellAmount: Int as coins;
    toAddress: Address;
}

contract CellWallet {
    balance: Int as coins = 0;
    owner: Address;
    master: Address;

    init(owner: Address, master: Address) {
        self.owner = owner;
        self.master = master;
    }

    get fun getBalance(): Int {
        return self.balance;
    }

    receive(msg: CellInternalTransfer) {
        let walletInit: StateInit = initOf CellWallet(msg.fromAddress, self.master);
        require(sender() == self.master || sender() == contractAddress(walletInit), "nur von CELL-Master oder eigener Wallet");
        self.balance = self.balance + msg.cellAmount;
    }

    receive(msg: CellTransfer) {
        require(sender() == self.owner, "nur vom Owner");
        require(msg.cellAmount > 0, "CELL-Menge muss groesser als 0 sein");
        require(self.balance >= msg.cellAmount, "Balance zu klein");
        self.balance = self.balance - msg.cellAmount;
        let walletInit: StateInit = initOf CellWallet(msg.toAddress, self.master);
        send(SendParameters{
            to: contractAddress(walletInit),
            value: ton("0.03"),
            code: walletInit.code,
            data: walletInit.data,
            body: CellInternalTransfer{
                queryId: msg.queryId,
                cellAmount: msg.cellAmount,
                fromAddress: self.owner,
            }.toCell(),
        });
    }

    bounced(msg: bounced<CellInternalTransfer>) {
        self.balance = self.balance + msg.cellAmount;
    }
}
