
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract StudentData {

    // Structure to store student details
    struct Student {
        uint rollNo;
        string name;
        uint age;
        string course;
    }

    // Array to store multiple students
    Student[] public students;

    // Add student details
    function addStudent(
        uint _rollNo,
        string memory _name,
        uint _age,
        string memory _course
    ) public {
        students.push(
            Student(_rollNo, _name, _age, _course)
        );
    }

    // Get student details using array index
    function getStudent(uint index)
        public
        view
        returns (uint, string memory, uint, string memory)
    {
        require(index < students.length, "Invalid student index");

        Student memory s = students[index];

        return (s.rollNo, s.name, s.age, s.course);
    }

    // Get total number of students
    function getStudentCount() public view returns (uint) {
        return students.length;
    }

    // Fallback function
    fallback() external payable {
        // Executes when no matching function is found
        // or calldata does not match a function
    }

    // Receive Ether directly
    receive() external payable {
    }
}






/*
4. Steps to Deploy the Smart Contract
Step 1: Open Remix IDE

Visit Remix IDE.

Create a new file called StudentData.sol and paste the Solidity program.

Step 2: Compile the Contract
1. Open Solidity Compiler.
2. Select compiler version 0.8.20.
3. Click Compile StudentData.sol.
4. Check for compilation errors.
Step 3: Connect MetaMask
1. Install MetaMask.
2. Select Ethereum Sepolia Test Network.
3. Obtain test ETH from a Sepolia faucet.
4. Connect MetaMask to Remix.
Step 4: Deploy the Contract
1. Open Deploy & Run Transactions.
2. Select Environment: Injected Provider - MetaMask.
3. Select the StudentData contract.
4. Click Deploy.
5. Confirm the transaction in MetaMask

5. Execute the Smart Contract
After deployment, expand the deployed StudentData contract.*/