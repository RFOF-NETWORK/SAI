// Pair-Contract (DEX-Pool) — ReadyPlayerOneTON-SAI.md, JETTONS TEIL E1 (2. Pair Contracts) + TEIL F
// 9 Paare x USDT + 9 Paare x GRAM = 18 Pools. Kein Pool fuer SAI 9 (nicht gepaart) und SAI 10 (kein Jetton).
// LP-Jetton = Anteil am Pool, selbst ein TEP-74 Jetton (eigener Master + Wallets).

message AddLiquidity {
    queryId: Int as uint64;
    saiAmount: Int as coins;
    quoteAmount: Int as coins;
    minLp: Int as coins;
}

message RemoveLiquidity {
    queryId: Int as uint64;
    lpAmount: Int as coins;
    minSai: Int as coins;
    minQuote: Int as coins;
}

message Swap {
    queryId: Int as uint64;
    saiInput: Int as coins;
    minQuoteOut: Int as coins;
}

const POOLS_USDT: Int = 9;
const POOLS_GRAM: Int = 9;
const POOLS_TOTAL: Int = 18;

contract SaiPair {
    saiMaster: Address;
    quote: Address;
    lpMaster: Address;
    reserveSai: Int as coins = 0;
    reserveQuote: Int as coins = 0;
    lpSupply: Int as coins = 0;
    istGram: Bool;

    init(saiMaster: Address, quote: Address, lpMaster: Address, istGram: Bool) {
        self.saiMaster = saiMaster;
        self.quote = quote;
        self.lpMaster = lpMaster;
        self.istGram = istGram;
    }

    get fun getReserves(): Int {
        return self.reserveSai * 1000000000 + self.reserveQuote;
    }

    get fun getLpSupply(): Int {
        return self.lpSupply;
    }

    fun lpFuer(saiAmount: Int, quoteAmount: Int): Int {
        if (self.lpSupply == 0) {
            return pow2(saiAmount * quoteAmount);
        }
        return min(saiAmount * self.lpSupply / self.reserveSai, quoteAmount * self.lpSupply / self.reserveQuote);
    }

    receive(msg: AddLiquidity) {
        let lp: Int = self.lpFuer(msg.saiAmount, msg.quoteAmount);
        require(lp >= msg.minLp, "LP unter Minimum (Slippage)");
        self.reserveSai = self.reserveSai + msg.saiAmount;
        self.reserveQuote = self.reserveQuote + msg.quoteAmount;
        self.lpSupply = self.lpSupply + lp;
        send(SendParameters{
            to: self.lpMaster,
            value: ton("0.05"),
            body: MintAnMaster{
                queryId: msg.queryId,
                toAddress: sender(),
                jettonAmount: lp,
                tonAmount: ton("0.05"),
            }.toCell(),
        });
    }

    receive(msg: RemoveLiquidity) {
        require(self.lpSupply >= msg.lpAmount && msg.lpAmount > 0, "LP-Anteil ungueltig");
        let saiOut: Int = msg.lpAmount * self.reserveSai / self.lpSupply;
        let quoteOut: Int = msg.lpAmount * self.reserveQuote / self.lpSupply;
        require(saiOut >= msg.minSai && quoteOut >= msg.minQuote, "Auszahlung unter Minimum (Slippage)");
        self.reserveSai = self.reserveSai - saiOut;
        self.reserveQuote = self.reserveQuote - quoteOut;
        self.lpSupply = self.lpSupply - msg.lpAmount;
    }

    receive(msg: Swap) {
        require(msg.saiInput > 0, "Swap-Eingabe > 0");
        require(self.reserveSai > 0 && self.reserveQuote > 0, "Pool ist leer");
        let quoteOut: Int = msg.saiInput * self.reserveQuote / (self.reserveSai + msg.saiInput);
        require(quoteOut >= msg.minQuoteOut, "Auszahlung unter Minimum (Slippage)");
        self.reserveSai = self.reserveSai + msg.saiInput;
        self.reserveQuote = self.reserveQuote - quoteOut;
    }
}
