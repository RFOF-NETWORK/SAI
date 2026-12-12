contract RejectCellTransfer {
    receive(msg: Slice) {
        throw(123);
    }
}
