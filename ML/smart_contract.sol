//RemixIDE
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract BankAccount {

    address public accountHolder;

    // Constructor
    constructor() {
        accountHolder = msg.sender;
    }

    // Deposit money
    function deposit() public payable {
        require(msg.value > 0, "Deposit amount must be greater than zero");
    }

    // Withdraw money
    function withdraw(uint amount) public {
        require(msg.sender == accountHolder, "Only account holder can withdraw");
        require(amount > 0, "Amount must be greater than zero");
        require(amount <= address(this).balance, "Insufficient balance");

        payable(accountHolder).transfer(amount);
    }

    // Show balance
    function showBalance() public view returns (uint) {
        return address(this).balance;
    }
}
