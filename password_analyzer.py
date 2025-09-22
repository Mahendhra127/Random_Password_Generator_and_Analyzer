"""
Simple Password Strength Checker
Basic password analysis demonstrating core Python programming concepts
Uses only built-in Python modules - no complex analysis!
"""

import re

class SimplePasswordChecker:
    """
    Simple password strength checker demonstrating basic Python concepts.
    
    This class showcases:
    - String analysis methods
    - Regular expressions (basic usage)
    - Conditional logic
    - Dictionary operations
    - List comprehensions
    """
    
    def __init__(self):
        """Initialize the checker with common weak patterns."""
        # Simple list of common weak passwords - demonstrates list usage
        self.common_weak = [
            "password", "123456", "123456789", "qwerty", "abc123",
            "password123", "admin", "letmein", "welcome", "monkey"
        ]
        
        # Simple patterns to avoid - demonstrates string operations
        self.bad_patterns = [
            "123", "abc", "qwe", "asd", "zxc", "111", "000"
        ]
    
    def check_strength(self, password):
        """
        Check password strength using simple rules.
        
        This method demonstrates:
        - String analysis (len, any, all functions)
        - Boolean operations
        - Dictionary creation
        - Conditional statements
        - List operations
        
        Args:
            password (str): Password to check
            
        Returns:
            dict: Strength analysis results
                - level: Strength level (Very Weak to Strong)
                - score: Numerical score (0-5)
                - tips: List of improvement suggestions
                - details: Breakdown of what was checked
        """
        if not password:
            return {
                'level': 'Very Weak',
                'score': 0,
                'tips': ['Enter a password first!'],
                'details': {}
            }
        
        # Initialize scoring - demonstrates variable initialization
        score = 0
        tips = []
        details = {}
        
        # Check 1: Length (demonstrates basic conditionals)
        length = len(password)
        details['length'] = length
        
        if length >= 12:
            score += 2  # Good length
            details['length_check'] = 'Excellent'
        elif length >= 8:
            score += 1  # Fair length  
            details['length_check'] = 'Good'
            tips.append("Consider 12+ characters for better security")
        else:
            details['length_check'] = 'Too short'
            tips.append("Use at least 8 characters")
        
        # Check 2: Character variety (demonstrates string methods and any())
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password)
        
        # Store character type info
        details['character_types'] = {
            'uppercase': has_upper,
            'lowercase': has_lower,
            'digits': has_digit,
            'symbols': has_symbol
        }
        
        # Count different character types - demonstrates list comprehension
        char_types = sum([has_upper, has_lower, has_digit, has_symbol])
        details['char_variety_count'] = char_types
        
        # Score based on character variety
        if char_types >= 4:
            score += 2
            details['variety_check'] = 'Excellent - all types'
        elif char_types >= 3:
            score += 1  
            details['variety_check'] = 'Good - 3 types'
        elif char_types >= 2:
            details['variety_check'] = 'Fair - 2 types'
            tips.append("Add more character types (symbols recommended)")
        else:
            details['variety_check'] = 'Poor - only 1 type'
            tips.append("Use uppercase, lowercase, numbers, and symbols")
        
        # Add specific missing types to tips
        missing_types = []
        if not has_upper: missing_types.append("uppercase letters")
        if not has_lower: missing_types.append("lowercase letters")  
        if not has_digit: missing_types.append("numbers")
        if not has_symbol: missing_types.append("symbols")
        
        if missing_types:
            tips.append(f"Add: {', '.join(missing_types)}")
        
        # Check 3: Common weak passwords (demonstrates membership testing)
        is_common = password.lower() in self.common_weak
        details['is_common_password'] = is_common
        
        if is_common:
            score -= 2  # Major penalty
            tips.append("Avoid common passwords")
            details['common_check'] = 'Failed - common password'
        else:
            score += 1
            details['common_check'] = 'Passed'
        
        # Check 4: Simple patterns (demonstrates basic pattern detection)
        has_bad_pattern = any(pattern in password.lower() for pattern in self.bad_patterns)
        details['has_simple_patterns'] = has_bad_pattern
        
        if has_bad_pattern:
            score -= 1
            tips.append("Avoid simple patterns like '123' or 'abc'")
            details['pattern_check'] = 'Failed - simple patterns found'
        else:
            details['pattern_check'] = 'Passed'
        
        # Check 5: Repeated characters (demonstrates regular expressions - basic)
        has_repeats = bool(re.search(r'(.)\1{2,}', password))  # 3+ same chars in a row
        details['has_repeated_chars'] = has_repeats
        
        if has_repeats:
            score -= 1
            tips.append("Avoid repeating characters")
            details['repeat_check'] = 'Failed - repeated characters'
        else:
            details['repeat_check'] = 'Passed'
        
        # Calculate final score and level - demonstrates conditional chains
        final_score = max(0, min(5, score))  # Clamp between 0 and 5
        
        # Determine strength level based on score
        if final_score <= 1:
            level = 'Very Weak'
        elif final_score <= 2:
            level = 'Weak'
        elif final_score <= 3:
            level = 'Fair'
        elif final_score <= 4:
            level = 'Good'
        else:
            level = 'Strong'
        
        # Return comprehensive results - demonstrates dictionary creation
        return {
            'level': level,
            'score': final_score,
            'tips': tips[:3] if tips else [],  # Limit to 3 tips
            'details': details
        }
    
    def get_password_info(self, password):
        """
        Get basic information about a password.
        
        Demonstrates:
        - String analysis methods
        - Dictionary comprehension concepts
        - Character counting
        
        Args:
            password (str): Password to analyze
            
        Returns:
            dict: Basic password information
        """
        if not password:
            return {'error': 'No password provided'}
        
        # Count different types of characters - demonstrates loops and conditionals
        char_counts = {
            'total': len(password),
            'uppercase': 0,
            'lowercase': 0,
            'digits': 0,
            'symbols': 0,
            'spaces': 0
        }
        
        # Analyze each character - demonstrates iteration and string methods
        for char in password:
            if char.isupper():
                char_counts['uppercase'] += 1
            elif char.islower():
                char_counts['lowercase'] += 1
            elif char.isdigit():
                char_counts['digits'] += 1
            elif char.isspace():
                char_counts['spaces'] += 1
            else:
                char_counts['symbols'] += 1
        
        # Calculate percentages - demonstrates mathematical operations
        total = char_counts['total']
        percentages = {}
        for key, value in char_counts.items():
            if key != 'total' and total > 0:
                percentages[f'{key}_percent'] = round((value / total) * 100, 1)
        
        # Combine counts and percentages
        return {**char_counts, **percentages}
    
    def compare_passwords(self, password1, password2):
        """
        Compare two passwords and return which is stronger.
        
        Demonstrates:
        - Method calling
        - Dictionary operations
        - Comparison operations
        
        Args:
            password1, password2 (str): Passwords to compare
            
        Returns:
            dict: Comparison results
        """
        result1 = self.check_strength(password1)
        result2 = self.check_strength(password2)
        
        comparison = {
            'password1_score': result1['score'],
            'password2_score': result2['score'],
            'password1_level': result1['level'],
            'password2_level': result2['level']
        }
        
        # Determine winner - demonstrates comparison and conditional logic
        if result1['score'] > result2['score']:
            comparison['stronger'] = 'password1'
            comparison['recommendation'] = 'First password is stronger'
        elif result2['score'] > result1['score']:
            comparison['stronger'] = 'password2'
            comparison['recommendation'] = 'Second password is stronger'
        else:
            comparison['stronger'] = 'tie'
            comparison['recommendation'] = 'Both passwords have equal strength'
        
        return comparison