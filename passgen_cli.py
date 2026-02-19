#!/usr/bin/env python3
"""
passgen-cli - Password and passphrase generator CLI

Generate secure passwords, passphrases, PINs, and API keys from the command line.
Designed for developers, sysadmins, and AI agents.
"""
import click
import json
import secrets
import string
import hashlib
import base64
from typing import List, Dict, Any


# Character sets
LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase  
DIGITS = string.digits
SYMBOLS = "!@#$%^&*"
SAFE_SYMBOLS = "!@#$%^&*-_=+"
EXTENDED_SYMBOLS = "!@#$%^&*()_+-=[]{}|;:,.<>?"
HEX_CHARS = "0123456789abcdef"


# Word lists for passphrases
COMMON_WORDS = [
    "apple", "beach", "chair", "dance", "eagle", "field", "grape", "house",
    "image", "juice", "knife", "lemon", "mouse", "night", "ocean", "plant",
    "quick", "river", "stone", "table", "under", "voice", "water", "youth",
    "zebra", "bread", "clock", "dream", "earth", "flame", "green", "happy",
    "light", "magic", "north", "paper", "queen", "radio", "smile", "truth",
    "unity", "value", "world", "extra", "young", "brave", "clean", "drive",
    "empty", "fresh", "glory", "heart", "ideal", "joint", "karma", "lucky",
    "music", "noble", "order", "peace", "quite", "royal", "solid", "tower",
    "urban", "vital", "waste", "exact", "youth", "zero"
]


def generate_password(
    length: int = 12,
    include_upper: bool = True,
    include_lower: bool = True,
    include_digits: bool = True,
    include_symbols: bool = True,
    safe_symbols: bool = False,
    exclude_similar: bool = False,
    custom_chars: str = None
) -> str:
    """Generate a random password with specified criteria."""
    chars = ""
    
    if custom_chars:
        chars = custom_chars
    else:
        if include_lower:
            chars += LOWERCASE
        if include_upper:
            chars += UPPERCASE
        if include_digits:
            chars += DIGITS
        if include_symbols:
            if safe_symbols:
                chars += SAFE_SYMBOLS
            else:
                chars += SYMBOLS
    
    if exclude_similar:
        # Remove similar looking characters
        similar = "il1Lo0O"
        chars = ''.join(c for c in chars if c not in similar)
    
    if not chars:
        raise ValueError("No character set available for password generation")
    
    return ''.join(secrets.choice(chars) for _ in range(length))


def generate_passphrase(
    words: int = 4,
    separator: str = "-",
    capitalize: bool = False,
    add_numbers: bool = False,
    number_digits: int = 2
) -> str:
    """Generate a passphrase using common words."""
    selected_words = [secrets.choice(COMMON_WORDS) for _ in range(words)]
    
    if capitalize:
        selected_words = [word.capitalize() for word in selected_words]
    
    passphrase = separator.join(selected_words)
    
    if add_numbers:
        number = ''.join(secrets.choice(DIGITS) for _ in range(number_digits))
        passphrase += separator + number
    
    return passphrase


def generate_pin(length: int = 4) -> str:
    """Generate a numeric PIN."""
    return ''.join(secrets.choice(DIGITS) for _ in range(length))


def generate_hex(length: int = 32) -> str:
    """Generate a random hex string."""
    return ''.join(secrets.choice(HEX_CHARS) for _ in range(length))


def generate_uuid() -> str:
    """Generate a UUID v4."""
    import uuid
    return str(uuid.uuid4())


def generate_base64_token(length: int = 32) -> str:
    """Generate a base64 token."""
    random_bytes = secrets.token_bytes(length)
    return base64.b64encode(random_bytes).decode('ascii').rstrip('=')


def calculate_entropy(password: str, charset_size: int = None) -> float:
    """Calculate password entropy in bits."""
    if charset_size is None:
        # Estimate charset size based on characters used
        has_lower = any(c in LOWERCASE for c in password)
        has_upper = any(c in UPPERCASE for c in password)
        has_digits = any(c in DIGITS for c in password)
        has_symbols = any(c in EXTENDED_SYMBOLS for c in password)
        
        charset_size = 0
        if has_lower:
            charset_size += 26
        if has_upper:
            charset_size += 26
        if has_digits:
            charset_size += 10
        if has_symbols:
            charset_size += len(EXTENDED_SYMBOLS)
    
    import math
    return len(password) * math.log2(charset_size) if charset_size > 0 else 0


def strength_assessment(password: str) -> Dict[str, Any]:
    """Assess password strength."""
    length = len(password)
    has_lower = any(c in LOWERCASE for c in password)
    has_upper = any(c in UPPERCASE for c in password)
    has_digits = any(c in DIGITS for c in password)
    has_symbols = any(c in EXTENDED_SYMBOLS for c in password)
    
    entropy = calculate_entropy(password)
    
    # Strength categories based on entropy
    if entropy >= 60:
        strength = "Very Strong"
    elif entropy >= 50:
        strength = "Strong"
    elif entropy >= 40:
        strength = "Medium"
    elif entropy >= 30:
        strength = "Weak"
    else:
        strength = "Very Weak"
    
    return {
        "length": length,
        "entropy_bits": round(entropy, 2),
        "strength": strength,
        "has_lowercase": has_lower,
        "has_uppercase": has_upper,
        "has_digits": has_digits,
        "has_symbols": has_symbols,
        "charset_variety": sum([has_lower, has_upper, has_digits, has_symbols])
    }


@click.group(invoke_without_command=True)
@click.option("--length", "-l", default=12, help="Password length (default: 12)")
@click.option("--count", "-n", default=1, help="Number of passwords to generate")
@click.option("--no-upper", is_flag=True, help="Exclude uppercase letters")
@click.option("--no-lower", is_flag=True, help="Exclude lowercase letters")
@click.option("--no-digits", is_flag=True, help="Exclude digits")
@click.option("--no-symbols", is_flag=True, help="Exclude symbols")
@click.option("--safe-symbols", is_flag=True, help="Use only safe symbols (!@#$%^&*-_=+)")
@click.option("--exclude-similar", is_flag=True, help="Exclude similar chars (il1Lo0O)")
@click.option("--custom-chars", help="Use custom character set")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
@click.pass_context
def cli(ctx, length, count, no_upper, no_lower, no_digits, no_symbols, 
        safe_symbols, exclude_similar, custom_chars, output_json):
    """Password and passphrase generator CLI.
    
    Generate secure passwords, passphrases, PINs, and API keys.
    
    Examples:
      passgen                           # Generate default password
      passgen -l 16 -n 5               # 5 passwords, 16 chars each
      passgen --no-symbols             # No special characters
      passgen --safe-symbols           # Safe symbols only
      passgen passphrase               # Generate passphrase
      passgen pin --length 6           # 6-digit PIN
    """
    if ctx.invoked_subcommand is None:
        # Default command: generate password
        passwords = []
        
        for _ in range(count):
            password = generate_password(
                length=length,
                include_upper=not no_upper,
                include_lower=not no_lower,
                include_digits=not no_digits,
                include_symbols=not no_symbols,
                safe_symbols=safe_symbols,
                exclude_similar=exclude_similar,
                custom_chars=custom_chars
            )
            passwords.append(password)
        
        if output_json:
            result = {
                "type": "password",
                "count": count,
                "length": length,
                "passwords": passwords,
                "config": {
                    "include_upper": not no_upper,
                    "include_lower": not no_lower,
                    "include_digits": not no_digits,
                    "include_symbols": not no_symbols,
                    "safe_symbols": safe_symbols,
                    "exclude_similar": exclude_similar,
                    "custom_chars": custom_chars
                }
            }
            click.echo(json.dumps(result, indent=2))
        else:
            for password in passwords:
                click.echo(password)


@cli.command()
@click.option("--words", "-w", default=4, help="Number of words (default: 4)")
@click.option("--separator", "-s", default="-", help="Word separator (default: -)")
@click.option("--capitalize", "-c", is_flag=True, help="Capitalize first letter of each word")
@click.option("--numbers", "-n", is_flag=True, help="Add numbers at the end")
@click.option("--number-digits", default=2, help="Number of digits to add (default: 2)")
@click.option("--count", default=1, help="Number of passphrases")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def passphrase(words, separator, capitalize, numbers, number_digits, count, output_json):
    """Generate word-based passphrases.
    
    Examples:
      passgen passphrase                    # apple-beach-chair-dance
      passgen passphrase -w 5 -c           # Apple-Beach-Chair-Dance-Eagle
      passgen passphrase --numbers          # apple-beach-chair-dance-42
      passgen passphrase -s " " -c -n       # Apple Beach Chair Dance 42
    """
    passphrases = []
    
    for _ in range(count):
        passphrase = generate_passphrase(
            words=words,
            separator=separator,
            capitalize=capitalize,
            add_numbers=numbers,
            number_digits=number_digits
        )
        passphrases.append(passphrase)
    
    if output_json:
        result = {
            "type": "passphrase",
            "count": count,
            "passphrases": passphrases,
            "config": {
                "words": words,
                "separator": separator,
                "capitalize": capitalize,
                "add_numbers": numbers,
                "number_digits": number_digits
            }
        }
        click.echo(json.dumps(result, indent=2))
    else:
        for passphrase in passphrases:
            click.echo(passphrase)


@cli.command()
@click.option("--length", "-l", default=4, help="PIN length (default: 4)")
@click.option("--count", "-n", default=1, help="Number of PINs")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def pin(length, count, output_json):
    """Generate numeric PINs.
    
    Examples:
      passgen pin                    # 4-digit PIN
      passgen pin -l 6 -n 5         # Five 6-digit PINs
    """
    pins = []
    
    for _ in range(count):
        pin = generate_pin(length)
        pins.append(pin)
    
    if output_json:
        result = {
            "type": "pin",
            "count": count,
            "length": length,
            "pins": pins
        }
        click.echo(json.dumps(result, indent=2))
    else:
        for pin in pins:
            click.echo(pin)


@cli.command()
@click.option("--length", "-l", default=32, help="Hex string length (default: 32)")
@click.option("--count", "-n", default=1, help="Number of hex strings")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def hex(length, count, output_json):
    """Generate random hex strings.
    
    Examples:
      passgen hex                    # 32-char hex string
      passgen hex -l 64 -n 3        # Three 64-char hex strings
    """
    hex_strings = []
    
    for _ in range(count):
        hex_string = generate_hex(length)
        hex_strings.append(hex_string)
    
    if output_json:
        result = {
            "type": "hex",
            "count": count,
            "length": length,
            "hex_strings": hex_strings
        }
        click.echo(json.dumps(result, indent=2))
    else:
        for hex_string in hex_strings:
            click.echo(hex_string)


@cli.command()
@click.option("--count", "-n", default=1, help="Number of UUIDs")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def uuid(count, output_json):
    """Generate UUID v4 identifiers.
    
    Examples:
      passgen uuid                   # Single UUID
      passgen uuid -n 5              # Five UUIDs
    """
    uuids = []
    
    for _ in range(count):
        uuid_string = generate_uuid()
        uuids.append(uuid_string)
    
    if output_json:
        result = {
            "type": "uuid",
            "count": count,
            "uuids": uuids
        }
        click.echo(json.dumps(result, indent=2))
    else:
        for uuid_string in uuids:
            click.echo(uuid_string)


@cli.command()
@click.option("--length", "-l", default=32, help="Token byte length (default: 32)")
@click.option("--count", "-n", default=1, help="Number of tokens")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def token(length, count, output_json):
    """Generate base64 API tokens.
    
    Examples:
      passgen token                  # 32-byte base64 token
      passgen token -l 48 -n 3      # Three 48-byte tokens
    """
    tokens = []
    
    for _ in range(count):
        token_string = generate_base64_token(length)
        tokens.append(token_string)
    
    if output_json:
        result = {
            "type": "token",
            "count": count,
            "byte_length": length,
            "tokens": tokens
        }
        click.echo(json.dumps(result, indent=2))
    else:
        for token_string in tokens:
            click.echo(token_string)


@cli.command()
@click.argument("password")
@click.option("--json", "output_json", is_flag=True, help="Output as JSON")
def strength(password, output_json):
    """Analyze password strength and entropy.
    
    Examples:
      passgen strength "mypassword"
      passgen strength "MyP@ssw0rd!" --json
    """
    analysis = strength_assessment(password)
    
    if output_json:
        click.echo(json.dumps(analysis, indent=2))
    else:
        click.echo(f"Password: {password}")
        click.echo(f"Length: {analysis['length']} characters")
        click.echo(f"Entropy: {analysis['entropy_bits']} bits")
        click.echo(f"Strength: {analysis['strength']}")
        click.echo(f"Character variety: {analysis['charset_variety']}/4")
        click.echo()
        click.echo("Character types:")
        click.echo(f"  Lowercase: {'✓' if analysis['has_lowercase'] else '✗'}")
        click.echo(f"  Uppercase: {'✓' if analysis['has_uppercase'] else '✗'}")
        click.echo(f"  Digits: {'✓' if analysis['has_digits'] else '✗'}")
        click.echo(f"  Symbols: {'✓' if analysis['has_symbols'] else '✗'}")


@cli.command()
def types():
    """List available generation types and examples."""
    types_info = {
        "password": {
            "description": "Random character passwords",
            "example": "X8k$m2P9qL5w",
            "command": "passgen -l 12"
        },
        "passphrase": {
            "description": "Word-based passphrases", 
            "example": "apple-beach-chair-dance",
            "command": "passgen passphrase -w 4"
        },
        "pin": {
            "description": "Numeric PINs",
            "example": "7429",
            "command": "passgen pin -l 4"
        },
        "hex": {
            "description": "Hexadecimal strings",
            "example": "a1b2c3d4e5f6789012345678",
            "command": "passgen hex -l 24"
        },
        "uuid": {
            "description": "UUID v4 identifiers",
            "example": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
            "command": "passgen uuid"
        },
        "token": {
            "description": "Base64 API tokens",
            "example": "mQz8kF3bX7vN2pL9wR1sA6tY4hJ5cE8uI",
            "command": "passgen token -l 24"
        }
    }
    
    click.echo("Available generation types:")
    click.echo()
    
    for type_name, info in types_info.items():
        click.echo(f"🔑 {type_name}")
        click.echo(f"   {info['description']}")
        click.echo(f"   Example: {info['example']}")
        click.echo(f"   Command: {info['command']}")
        click.echo()


if __name__ == "__main__":
    cli()