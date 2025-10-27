class TableNode:
    def __init__(self, table_name):
        self.table_name = table_name
        self.next = None

# Node for tables   #course artık table student da computer
class ComputerNode:
    def __init__(self, name):
        self.name = name
        self.tables = None  # Each table has their computer list
        self.next = None

# Linked list for tables
class ComputerList:
    def __init__(self):
        self.head = None

    def add_computer(self, name):
        new_computer = ComputerNode(name)
        if self.head is None:
            self.head = new_computer
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_computer

    def find_computer(self, name):
        temp = self.head
        while temp:
            if temp.name == name:
                return temp
            temp = temp.next
        return None

    def add_tables(self, name, table_name):
        computer = self.find_computer(name)
        if computer is None:
            print(f"computer named {name} was not found.")
            return
        new_table = TableNode(table_name)
        if computer.tables is None:
            computer.tables = new_table
        else:
            temp = computer.tables
            while temp.next:
                temp = temp.next
            temp.next = new_table

    def display(self):
        temp_computer = self.head
        while temp_computer:
            print(f"\ Computer: {temp_computer.name}")
            if temp_computer.tables is None:
                print("No tables added yet.")
            else:
                temp_table = temp_computer.tables
                while temp_table:
                    print(f"Table Name: {temp_table.table_name}")
                    temp_table = temp_table.next
            temp_computer = temp_computer.next


# -------------------------
# Example usage
# -------------------------
computers = ComputerList()

# Add students
computers.add_computer("windows")
computers.add_computer("apple")

# Add courses
computers.add_tables("windows", "beyaz")
computers.add_tables("apple", "siyah" )

# Display all
computers.display()