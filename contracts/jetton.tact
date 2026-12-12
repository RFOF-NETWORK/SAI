// SAI Jetton Master — TEP-74 (ReadyPlayerOneTON-SAI.md, JETTONS TEIL B1 + G1)
// Mint nur durch admin (SAI 10 Bridge) nach Lock-Event auf SAI 0 — 1:1, kein eigenes Supply.
// DECIMALS = 9 (1 display = 10^9 base units). Bridge ist admin fuer alle SAI 0–9, nie fuer USDT/GRAM.

message Mint {
    queryId: Int as uint64;
    toAddress: Address;
    jettonAmount: Int as coins;
    tonAmount: Int as coins;
}

message JettonBurnNotification {
    queryId: Int as uint64;
    jettonAmount: Int as coins;
    responseAddress: Address?;
}

message ChangeAdmin {
    queryId: Int as uint64;
    newAdmin: Address;
}

message InternalTransfer {
    queryId: Int as uint64;
    jettonAmount: Int as coins;
    fromAddress: Address;
    responseAddress: Address?;
}

contract SaiJettonMaster {
    totalSupply: Int as coins = 0;
    admin: Address;
    content: Cell;
    walletCode: Cell;

    init(admin: Address, content: Cell, walletCode: Cell) {
        self.admin = admin;
        self.content = content;
        self.walletCode = walletCode;
    }

    fun walletAddress(owner: Address): Address {
        return contractAddress(initOf SaiJettonWallet(owner, myAddress()));
    }

    get fun getWalletAddress(owner: Address): Address {
        return self.walletAddress(owner);
    }

    get fun getJettonData(): Int {
        return self.totalSupply;
    }

    get fun getAdmin(): Address {
        return self.admin;
    }

    receive(msg: Mint) {
        require(sender() == self.admin, "Mint nur durch SAI 10 Bridge (admin)");
        self.totalSupply = self.totalSupply + msg.jettonAmount;
        let walletInit: StateInit = initOf SaiJettonWallet(msg.toAddress, myAddress());
        send(SendParameters{
            to: contractAddress(walletInit),
            value: msg.tonAmount,
            stateInit: walletInit,
            body: InternalTransfer{
                queryId: msg.queryId,
                jettonAmount: msg.jettonAmount,
                fromAddress: self.admin,
                responseAddress: msg.toAddress,
            }.toCell(),
        });
    }

    receive(msg: JettonBurnNotification) {
        let walletInit: StateInit = initOf SaiJettonWallet(msg.responseAddress!!, myAddress());
        require(sender() == contractAddress(walletInit), "Burn-Notification nur von eigener Wallet");
        self.totalSupply = self.totalSupply - msg.jettonAmount;
        require(self.totalSupply >= 0, "Supply faellt nie unter 0");
    }

    receive(msg: ChangeAdmin) {
        require(sender() == self.admin, "Change-Admin nur durch admin");
        self.admin = msg.newAdmin;
    }
}

// SAI Jetton Wallet — TEP-74 (JETTONS TEIL B2, C1, G2)
// Custom 8x12,5%-Split: 25% LOCK + 25% PRICE + 12,5% PoW + 12,5% PoS + 25% Empfaenger.

const OP_TRANSFER: Int = 0x0f8a7ea5;
const OP_INTERNAL_TRANSFER: Int = 0x178d4519;
const OP_BURN: Int = 0x595f07bc;
const OP_CHANGE_ADMIN: Int = 0x7bdd97de;
const OP_TRANSFER_CUSTOM: Int = 0x5f95e4a3;
const BP_LOCK: Int = 2500;
const BP_PRICE: Int = 2500;
const BP_POW: Int = 1250;
const BP_POS: Int = 1250;
const BP_EMPFAENGER: Int = 2500;

message Transfer {
    queryId: Int as uint64;
    jettonAmount: Int as coins;
    toAddress: Address;
    responseAddress: Address?;
}

message Burn {
    queryId: Int as uint64;
    jettonAmount: Int as coins;
    responseAddress: Address?;
}

message PoolAddresses {
    lock: Address;
    price: Address;
    pow: Address;
    pos: Address;
}

message TransferCustom {
    queryId: Int as uint64;
    jettonAmount: Int as coins;
    toAddress: Address;
    responseAddress: Address?;
}

contract SaiJettonWallet {
    balance: Int as coins = 0;
    owner: Address;
    master: Address;
    pools: PoolAddresses?;

    init(owner: Address, master: Address) {
        self.owner = owner;
        self.master = master;
    }

    get fun getWalletData(): Int {
        return self.balance;
    }

    fun forwardInternal(to: Address, amount: Int, from: Address, response: Address?) {
        let walletInit: StateInit = initOf SaiJettonWallet(to, self.master);
        send(SendParameters{
            to: contractAddress(walletInit),
            value: ton("0.03"),
            stateInit: walletInit,
            body: InternalTransfer{
                queryId: 0,
                jettonAmount: amount,
                fromAddress: from,
                responseAddress: response,
            }.toCell(),
        });
    }

    receive(msg: InternalTransfer) {
        let walletInit: StateInit = initOf SaiJettonWallet(msg.fromAddress, self.master);
        require(sender() == contractAddress(walletInit), "internal_transfer nur von Wallet desselben Masters");
        self.balance = self.balance + msg.jettonAmount;
    }

    receive(msg: Transfer) {
        require(sender() == self.owner, "transfer nur vom Owner");
        require(self.balance >= msg.jettonAmount, "Balance zu klein");
        self.balance = self.balance - msg.jettonAmount;
        self.forwardInternal(msg.toAddress, msg.jettonAmount, self.owner, msg.responseAddress);
    }

    receive(msg: TransferCustom) {
        require(sender() == self.owner, "transfer_custom nur vom Owner");
        require(self.balance >= msg.jettonAmount, "Balance zu klein");
        let p: PoolAddresses = self.pools!!;
        self.balance = self.balance - msg.jettonAmount;
        let lockAnteil: Int = msg.jettonAmount * BP_LOCK / 10000;
        let priceAnteil: Int = msg.jettonAmount * BP_PRICE / 10000;
        let powAnteil: Int = msg.jettonAmount * BP_POW / 10000;
        let posAnteil: Int = msg.jettonAmount * BP_POS / 10000;
        let empfaengerAnteil: Int = msg.jettonAmount * BP_EMPFAENGER / 10000;
        self.forwardInternal(p.lock, lockAnteil, self.owner, null);
        self.forwardInternal(p.price, priceAnteil, self.owner, null);
        self.forwardInternal(p.pow, powAnteil, self.owner, null);
        self.forwardInternal(p.pos, posAnteil, self.owner, null);
        self.forwardInternal(msg.toAddress, empfaengerAnteil, self.owner, msg.responseAddress);
    }

    receive(msg: Burn) {
        require(sender() == self.owner, "burn nur vom Owner");
        require(self.balance >= msg.jettonAmount, "Balance zu klein");
        self.balance = self.balance - msg.jettonAmount;
        send(SendParameters{
            to: self.master,
            value: ton("0.02"),
            body: JettonBurnNotification{
                queryId: msg.queryId,
                jettonAmount: msg.jettonAmount,
                responseAddress: msg.responseAddress,
            }.toCell(),
        });
    }
}
