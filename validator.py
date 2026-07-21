def validate_data(name, email, phone):
    # Check if any field is empty
    if not name or not email or not phone:
        print("Invalid Data")
        return False
    
    # Email must contain @
    if "@" not in email:
        print("Invalid Data")
        return False
    
    # Phone must be exactly 11 digits
    if not phone.isdigit() or len(phone) != 11:
        print("Invalid Data")
        return False
    
    # All validations passed
    print("Valid Data")
    return True


# Example usage (you can modify or remove this)
if __name__ == "__main__":
    name = input("Enter Name: ").strip()
    email = input("Enter Email: ").strip()
    phone = input("Enter Phone: ").strip()
    
    validate_data(name, email, phone)