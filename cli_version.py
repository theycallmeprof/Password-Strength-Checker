# ==================================================
# CONFIGURATION
# ==================================================

MIN_LENGTH = 8


# ==================================================
# PASSWORD ANALYSIS
# ==================================================

def check_password_strength(password):
    """
    Analyze password strength based on:
    - Minimum length
    - Uppercase letters
    - Lowercase letters
    - Numbers
    - Special symbols
    """

    # Check individual password requirements
    uppercase = any(char.isupper() for char in password)
    lowercase = any(char.islower() for char in password)
    numbers = any(char.isdigit() for char in password)

    # A special symbol must not be:
    # - A letter
    # - A number
    # - A whitespace character
    special = any(
        not char.isalnum() and not char.isspace()
        for char in password
    )
    # Check if password meets minimum length requirement
    length_check = len(password) >= MIN_LENGTH

    # Store all check results
    checks = {
        "length": length_check,
        "uppercase": uppercase,
        "lowercase": lowercase,
        "digit": numbers,
        "symbol": special
    }

    # Immediate failure if password is too short
    if not length_check:
        return "Weak", 0, checks

    # Calculate score
    score = sum(checks.values())

    # Classify password strength
    if score <= 2:
        strength = "Weak"

    elif score <= 4:
        strength = "Medium"

    else:
        strength = "Strong"

    return strength, score, checks


# ==================================================
# RECOMMENDATIONS
# ==================================================

def generate_recommendations(checks):
    """
    Generate recommendations based on failed checks.
    """

    recommendations = []

    if not checks["length"]:
        recommendations.append(
            f"Use at least {MIN_LENGTH} characters."
        )

    if not checks["uppercase"]:
        recommendations.append(
            "Add at least one uppercase letter."
        )

    if not checks["lowercase"]:
        recommendations.append(
            "Add at least one lowercase letter."
        )

    if not checks["digit"]:
        recommendations.append(
            "Add at least one number."
        )

    if not checks["symbol"]:
        recommendations.append(
            "Add at least one special symbol."
        )

    return recommendations


# ==================================================
# DISPLAY RESULTS
# ==================================================

def display_results(strength, score, checks):
    """
    Display password analysis results.
    """

    print("\n" + "=" * 50)
    print("PASSWORD SECURITY ANALYSIS")
    print("=" * 50)

    print(f"\nPassword Strength : {strength}")
    print(f"Security Score    : {score}/5")

    print("\nSecurity Checks:")

    check_messages = {
        "length": f"Minimum {MIN_LENGTH} characters",
        "uppercase": "Contains uppercase letter",
        "lowercase": "Contains lowercase letter",
        "digit": "Contains number",
        "symbol": "Contains special symbol"
    }

    for key, message in check_messages.items():
        symbol = "✓" if checks[key] else "✗"
        print(f"[{symbol}] {message}")

    # Generate recommendations
    recommendations = generate_recommendations(checks)

    if recommendations:
        print("\nSecurity Recommendations:")

        for recommendation in recommendations:
            print(f"- {recommendation}")

    else:
        print(
            "\nAll security requirements passed."
        )

    print("\nSecurity Note:")
    print(
        "This checker uses rule-based analysis and does not "
        "verify whether a password has appeared in a data breach."
    )

    print("=" * 50)


# ==================================================
# MAIN PROGRAM
# ==================================================

def main():
    """
    Main program execution.
    """

    print("=" * 50)
    print("PASSWORD STRENGTH CHECKER")
    print("=" * 50)

    # Allow password to be visible while user types using standard input()
    password = input(
        "\nEnter your password: "
    )

    # Prevent empty password
    if not password:
        print("\nError: Password cannot be empty.")
        return

    # Analyze password
    strength, score, checks = check_password_strength(
        password
    )

    # Display results
    display_results(
        strength,
        score,
        checks
    )


# ==================================================
# PROGRAM ENTRY POINT
# ==================================================

if __name__ == "__main__":
    main()