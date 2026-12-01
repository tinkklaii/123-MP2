
# 2025-08633
# HUFFMAN CODING ALGORITHM


class SortedPQ(DLLPriorityQueue):

    def user_input(self):
        # Accepts string from user
        user_input = input("Enter string input: ")

        # Checks if input is empty
        if user_input == "":
            raise ValueError("Input cannot be empty.")

        return user_input

    def calculate_freq(self, string):
        # Creates empty dictionary for frequencies
        frequencies = {}

        # Counts occurrences of each character
        for char in string:
            if char in frequencies:
                frequencies[char] += 1
            else:
                frequencies[char] = 1

        return frequencies

    def insert(self, key, value):
        new_entry = Entry(key, value)
        new_node = DLLNode(new_entry)

        current = self.head_guard.get_next()

        while current != self.tail_guard:
            current_key = current.get_item().key

            if key < current_key:
                break

            current = current.get_next()

        prev_node = current.get_prev()

        new_node.set_prev(prev_node)
        new_node.set_next(current)

        prev_node.set_next(new_node)
        current.set_prev(new_node)

        self.size += 1

    def remove_min(self):
        if self.is_empty():
            raise Exception("Empty PQ: cannot remove min")

        min_node = self.head_guard.get_next()
        next_node = min_node.get_next()

        self.head_guard.set_next(next_node)
        next_node.set_prev(self.head_guard)
        min_node.set_prev(None)
        min_node.set_next(None)

        self.size -= 1

        return min_node.get_item()

    def min(self):
        if self.is_empty():
            raise Exception("Empty PQ: no min")

        minimum = self.head_guard.get_next()

        return minimum.get_item()

    def build_tree(self, frequencies):
        # Creates empty priority queue
        queue = SortedPQ()

        # Creates leaf node for each unique character
        for char in frequencies:
            freq = frequencies[char]

            # Stores character and frequency in node
            node = DLLNode((char, freq))

            # Inserts node into priority queue
            queue.insert(freq, node)

        # Repeats until only one node remains
        while queue.size > 1:

            # Removes two nodes with lowest frequencies
            first = queue.remove_min()
            second = queue.remove_min()

            # Calculates combined frequency
            total = first.key + second.key

            # Creates internal node
            parent = DLLNode((None, total))

            # Assigns first node as left child
            parent.set_prev(first.value)

            # Assigns second node as right child
            parent.set_next(second.value)

            # Inserts combined node into priority queue
            queue.insert(total, parent)

        # Returns root of Huffman Tree
        return queue.remove_min().value

    def generate_codes(self, root, code, codes):
        # Checks if current node exists
        if root == None:
            return

        char, freq = root.get_item()

        # Checks if current node is a leaf
        if root.get_prev() == None and \
           root.get_next() == None:

            # Handles strings with only one unique character
            if code == "":
                code = "0"

            # Stores character and corresponding code
            codes[char] = code

            return

        # Assigns 0 to left edge
        self.generate_codes(
            root.get_prev(), code + "0", codes
        )

        # Assigns 1 to right edge
        self.generate_codes(
            root.get_next(), code + "1", codes
        )

    def encode(self, string, codes):
        # Creates empty encoded string
        encoded = ""

        # Replaces each character with its Huffman Code
        for char in string:
            encoded += codes[char]

        return encoded

    def decode(self, root, encoded):
        # Creates empty decoded string
        decoded = ""

        current = root

        # Handles tree with only one unique character
        if root.get_prev() == None and \
           root.get_next() == None:

            char, freq = root.get_item()

            for bit in encoded:
                if bit != "0":
                    raise ValueError("Invalid Huffman Code.")

                decoded += char

            return decoded

        # Traverses tree using encoded bits
        for bit in encoded:

            # Traverses left subtree
            if bit == "0":
                current = current.get_prev()

            # Traverses right subtree
            elif bit == "1":
                current = current.get_next()

            else:
                raise ValueError("Invalid Huffman Code.")

            if current == None:
                raise ValueError("Invalid Huffman Code.")

            # Checks if current node is a leaf
            if current.get_prev() == None and \
               current.get_next() == None:

                char, freq = current.get_item()

                # Adds character to decoded string
                decoded += char

                # Returns to root for next character
                current = root

        # Checks if encoded string ends at a complete code
        if current != root:
            raise ValueError("Incomplete Huffman Code.")

        return decoded

    def display_tree(self, root, level=0, edge=""):
        # Checks if current node exists
        if root == None:
            return

        char, freq = root.get_item()

        # Displays right subtree
        self.display_tree(
            root.get_next(), level + 1, "1"
        )

        # Creates indentation
        indent = "    " * level

        # Displays internal node
        if char == None:
            print(indent + edge + " [" + str(freq) + "]")

        # Displays leaf node
        else:
            print(indent + edge + " " +
                  repr(char) + ": " + str(freq))

        # Displays left subtree
        self.display_tree(
            root.get_prev(), level + 1, "0"
        )

    def display_table(self, frequencies, codes):
        # Displays table headings
        print("\nHUFFMAN CODE TABLE")
        print("-" * 50)

        print(f"{'Character':<12}"
              f"{'Frequency':<12}"
              f"{'Code':<16}"
              f"{'Size':<10}")

        print("-" * 50)

        total_freq = 0
        total_size = 0

        # Displays information for each character
        for char in sorted(frequencies):

            freq = frequencies[char]
            code = codes[char]

            # Calculates encoded size of character
            size = freq * len(code)

            print(f"{repr(char):<12}"
                  f"{freq:<12}"
                  f"{code:<16}"
                  f"{size:<10}")

            total_freq += freq
            total_size += size

        print("-" * 50)

        # Displays total frequency and size
        print(f"{'TOTAL':<12}"
              f"{total_freq:<12}"
              f"{'':<16}"
              f"{total_size:<10}")

    def display_size(self, string, frequencies, encoded):
        # Calculates original size in bits using UTF-8
        original_bits = len(string.encode("utf-8")) * 8

        # Calculates encoded string size
        encoded_bits = len(encoded)

        # Calculates size of unique characters
        character_bits = 0

        for char in frequencies:
            character_bits += len(char.encode("utf-8")) * 8

        # Uses overhead convention from given example
        tree_bits = len(string)

        # Calculates compressed size
        compressed_bits = (
            character_bits + tree_bits + encoded_bits
        )

        # Calculates number of bits saved
        saved_bits = original_bits - compressed_bits

        # Calculates percentage reduction
        reduction = (saved_bits / original_bits) * 100

        print("\nSIZE COMPARISON")
        print("-" * 40)

        print("Original size:", original_bits, "bits")
        print("Character storage:", character_bits, "bits")
        print("Tree overhead estimate:", tree_bits, "bits")
        print("Encoded string size:", encoded_bits, "bits")
        print("Total compressed size:", compressed_bits, "bits")
        print("Bits saved:", saved_bits, "bits")
        print(f"Size reduction: {reduction:.2f}%")

        # Checks if compression reduced the size
        if compressed_bits >= original_bits:
            print("No size reduction using this estimate.")

    def run(self):
        try:
            # Accepts user input
            string = self.user_input()

            # Calculates character frequencies
            frequencies = self.calculate_freq(string)

            # Builds Huffman Tree
            root = self.build_tree(frequencies)

            # Creates dictionary for Huffman Codes
            codes = {}

            # Generates Huffman Codes
            self.generate_codes(root, "", codes)

            # Encodes original string
            encoded = self.encode(string, codes)

            # Decodes encoded string
            decoded = self.decode(root, encoded)

            # Displays Huffman Tree
            print("\nHUFFMAN TREE")
            self.display_tree(root)

            # Displays Huffman Code Table
            self.display_table(frequencies, codes)

            # Displays original, encoded and decoded strings
            print("\nOriginal string:", string)
            print("Encoded string:", encoded)
            print("Decoded string:", decoded)

            # Displays size comparison
            self.display_size(string, frequencies, encoded)

        except Exception as error:
            print("Error:", error)


# Creates Huffman Coding program
huffman = SortedPQ()

# Executes program
huffman.run()

