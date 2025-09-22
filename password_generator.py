"""
Password Generator Module
Simple password generation demonstrating core Python concepts
Uses only built-in Python modules: random, string
"""

import random
import string

class PasswordGenerator:
    """
    Simple password generator class demonstrating Python OOP basics.
    
    This class showcases:
    - Class initialization (__init__)
    - Instance methods
    - String manipulation
    - Random selection algorithms
    - Input validation
    """
    
    def __init__(self):
        """Initialize the generator with character sets."""
        # Define character pools using string module constants
        self.uppercase = string.ascii_uppercase     # ABCDEFGHIJKLMNOPQRSTUVWXYZ
        self.lowercase = string.ascii_lowercase     # abcdefghijklmnopqrstuvwxyz
        self.digits = string.digits                 # 0123456789
        self.symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?" # Common safe symbols
        
    def create_password(self, length=12, use_uppercase=True, use_lowercase=True, 
                       use_digits=True, use_symbols=False):
        """
        Generate a password based on specified criteria.
        
        This method demonstrates:
        - Parameter handling with defaults
        - Boolean logic
        - String concatenation
        - List operations
        - Random selection
        - Error handling
        
        Args:
            length (int): Password length (6-30 characters)
            use_uppercase (bool): Include uppercase letters
            use_lowercase (bool): Include lowercase letters
            use_digits (bool): Include numbers
            use_symbols (bool): Include symbols
            
        Returns:
            str: Generated password
            
        Raises:
            ValueError: If invalid parameters provided
        """
        # Input validation - demonstrates error handling
        if not isinstance(length, int) or length < 6 or length > 30:
            raise ValueError("Length must be an integer between 6 and 30")
            
        # Build character pool based on user preferences
        available_chars = ""
        required_chars = []  # Ensure at least one from each selected type
        
        # Conditional logic to build character set
        if use_uppercase:
            available_chars += self.uppercase
            required_chars.append(random.choice(self.uppercase))
            
        if use_lowercase:
            available_chars += self.lowercase
            required_chars.append(random.choice(self.lowercase))
            
        if use_digits:
            available_chars += self.digits
            required_chars.append(random.choice(self.digits))
            
        if use_symbols:
            available_chars += self.symbols
            required_chars.append(random.choice(self.symbols))
        
        # Validate that at least one character type is selected
        if not available_chars:
            raise ValueError("At least one character type must be selected")
        
        # Generate password using list operations
        password_chars = required_chars.copy()  # Start with required characters
        
        # Fill remaining length with random characters
        remaining_length = length - len(required_chars)
        for _ in range(remaining_length):
            password_chars.append(random.choice(available_chars))
        
        # Shuffle to avoid predictable patterns - demonstrates list methods
        random.shuffle(password_chars)
        
        # Convert list to string and return
        return "".join(password_chars)
    
    def get_character_info(self, use_uppercase=True, use_lowercase=True, 
                          use_digits=True, use_symbols=False):
        """
        Get information about the character set being used.
        
        Demonstrates:
        - Dictionary creation and manipulation
        - Conditional counting
        - Data structure organization
        
        Returns:
            dict: Information about character pool
        """
        info = {
            'total_possible_chars': 0,
            'character_types': [],
            'pool_breakdown': {}
        }
        
        # Count characters and build info - demonstrates dictionary operations
        if use_uppercase:
            info['total_possible_chars'] += len(self.uppercase)
            info['character_types'].append('Uppercase')
            info['pool_breakdown']['Uppercase'] = len(self.uppercase)
            
        if use_lowercase:
            info['total_possible_chars'] += len(self.lowercase)
            info['character_types'].append('Lowercase')
            info['pool_breakdown']['Lowercase'] = len(self.lowercase)
            
        if use_digits:
            info['total_possible_chars'] += len(self.digits)
            info['character_types'].append('Digits')
            info['pool_breakdown']['Digits'] = len(self.digits)
            
        if use_symbols:
            info['total_possible_chars'] += len(self.symbols)
            info['character_types'].append('Symbols')
            info['pool_breakdown']['Symbols'] = len(self.symbols)
            
        return info
    
    def create_multiple_passwords(self, count=5, **kwargs):
        """
        Generate multiple passwords - demonstrates loops and **kwargs usage.
        
        Args:
            count (int): Number of passwords to generate
            **kwargs: Arguments to pass to create_password()
            
        Returns:
            list: List of generated passwords
        """
        passwords = []
        for i in range(count):
            password = self.create_password(**kwargs)
            passwords.append(password)
        return passwords
    
    def create_memorable_password(self, word_count=3, separator="-", add_numbers=True):
        """
        Create a memorable password using random words and numbers.
        
        Demonstrates:
        - Alternative password generation approach
        - String formatting and manipulation
        - List comprehensions
        
        Args:
            word_count (int): Number of words to use
            separator (str): Character to separate words
            add_numbers (bool): Whether to add numbers
            
        Returns:
            str: Memorable password
        """
        # Simple word list - in real app, this could be from a file
        simple_words = [
            "apple", "beach", "cloud", "dance", "eagle", "flame", "green", "happy",
            "island", "jungle", "kite", "lemon", "moon", "night", "ocean", "peace",
            "quiet", "river", "smile", "tree", "under", "valley", "water", "yellow"
        ]
        
        # Select random words - demonstrates list operations
        selected_words = []
        for _ in range(word_count):
            word = random.choice(simple_words)
            # Capitalize first letter - demonstrates string methods
            selected_words.append(word.capitalize())
        
        # Join words with separator
        password = separator.join(selected_words)
        
        # Add random numbers if requested
        if add_numbers:
            password += str(random.randint(10, 99))
            
        return password