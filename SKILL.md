# passgen-cli - AI Agent Integration Guide

Password and passphrase generator CLI designed for AI agent automation.

## Quick Command Reference

| Command | Purpose | JSON Output | Common Options |
|---------|---------|-------------|----------------|
| `passgen` | Generate passwords | ✅ | `-l LENGTH -n COUNT --json` |
| `passgen passphrase` | Word-based passphrases | ✅ | `-w WORDS -s SEP --json` |
| `passgen pin` | Numeric PINs | ✅ | `-l LENGTH -n COUNT --json` |
| `passgen hex` | Hex strings | ✅ | `-l LENGTH -n COUNT --json` |
| `passgen uuid` | UUID v4 | ✅ | `-n COUNT --json` |
| `passgen token` | Base64 tokens | ✅ | `-l BYTES -n COUNT --json` |
| `passgen strength <password>` | Analyze strength | ✅ | `--json` |
| `passgen types` | List all types | ❌ | N/A |

## Installation

```bash
pip install passgen-cli
```

## JSON Output Schemas

### Password Generation

```bash
passgen -l 16 --json
```

```json
{
  "type": "password",
  "count": 1,
  "length": 16,
  "passwords": ["X8k$m2P9qL5w3R7z"],
  "config": {
    "include_upper": true,
    "include_lower": true,
    "include_digits": true,
    "include_symbols": true,
    "safe_symbols": false,
    "exclude_similar": false,
    "custom_chars": null
  }
}
```

### Passphrase Generation

```bash
passgen passphrase -w 4 --json
```

```json
{
  "type": "passphrase",
  "count": 1,
  "passphrases": ["apple-beach-chair-dance"],
  "config": {
    "words": 4,
    "separator": "-",
    "capitalize": false,
    "add_numbers": false,
    "number_digits": 2
  }
}
```

### PIN Generation

```bash
passgen pin -l 6 --json
```

```json
{
  "type": "pin",
  "count": 1,
  "length": 6,
  "pins": ["185047"]
}
```

### UUID Generation

```bash
passgen uuid -n 3 --json
```

```json
{
  "type": "uuid",
  "count": 3,
  "uuids": [
    "f47ac10b-58cc-4372-a567-0e02b2c3d479",
    "550e8400-e29b-41d4-a716-446655440000",
    "6ba7b810-9dad-11d1-80b4-00c04fd430c8"
  ]
}
```

### Token Generation

```bash
passgen token -l 32 --json
```

```json
{
  "type": "token",
  "count": 1,
  "byte_length": 32,
  "tokens": ["mQz8kF3bX7vN2pL9wR1sA6tY4hJ5cE8uI0oP2qR3sT4u"]
}
```

### Hex Generation

```bash
passgen hex -l 32 --json
```

```json
{
  "type": "hex",
  "count": 1,
  "length": 32,
  "hex_strings": ["a1b2c3d4e5f6789012345678901234ab"]
}
```

### Strength Analysis

```bash
passgen strength "MyP@ssw0rd!" --json
```

```json
{
  "length": 11,
  "entropy_bits": 65.42,
  "strength": "Very Strong",
  "has_lowercase": true,
  "has_uppercase": true,
  "has_digits": true,
  "has_symbols": true,
  "charset_variety": 4
}
```

## Common Automation Patterns

### Generate Database Password
```bash
# Strong password for database
DB_PASSWORD=$(passgen -l 20 --safe-symbols)

# Or with JSON parsing
DB_PASSWORD=$(passgen -l 20 --safe-symbols --json | jq -r '.passwords[0]')
```

### Generate API Keys
```bash
# Base64 token for API authentication
API_KEY=$(passgen token -l 32 --json | jq -r '.tokens[0]')

# Hex string for webhooks
WEBHOOK_SECRET=$(passgen hex -l 32 --json | jq -r '.hex_strings[0]')
```

### Generate User Credentials
```bash
# Batch generate 100 user passwords
passgen -l 12 -n 100 --json | jq -r '.passwords[]' > user_passwords.txt

# Memorable passphrases for manual entry
passgen passphrase -c -n -w 3 --json | jq -r '.passphrases[0]'
# → "Apple-Beach-Chair-42"
```

### Generate Test Data
```bash
# UUIDs for test records
passgen uuid -n 1000 --json | jq -r '.uuids[]' > test_uuids.txt

# PINs for MFA testing
passgen pin -l 6 -n 50 --json | jq -r '.pins[]'
```

### Validate Password Strength
```bash
# Check if password meets criteria
PASSWORD="candidate_password"
STRENGTH=$(passgen strength "$PASSWORD" --json)
ENTROPY=$(echo "$STRENGTH" | jq -r '.entropy_bits')

if (( $(echo "$ENTROPY >= 50" | bc -l) )); then
  echo "Password acceptable"
else
  echo "Password too weak"
fi
```

### Configuration Management
```bash
# Generate secrets for environment files
echo "DB_PASSWORD=$(passgen -l 20 --safe-symbols)" >> .env
echo "JWT_SECRET=$(passgen token -l 48 --json | jq -r '.tokens[0]')" >> .env
echo "SESSION_SECRET=$(passgen hex -l 32 --json | jq -r '.hex_strings[0]')" >> .env
```

## Security Features

### Character Set Control
```bash
# Exclude problematic characters (0/O, 1/l/I)
passgen --exclude-similar -l 16

# Use only safe symbols (no quotes, brackets, etc.)
passgen --safe-symbols -l 16

# Custom character set
passgen --custom-chars "ABCDEF0123456789" -l 16
```

### Strength Requirements
```bash
# Generate until minimum entropy is met
while true; do
  PASSWORD=$(passgen -l 12)
  ENTROPY=$(passgen strength "$PASSWORD" --json | jq -r '.entropy_bits')
  if (( $(echo "$ENTROPY >= 60" | bc -l) )); then
    echo "$PASSWORD"
    break
  fi
done
```

## Integration Examples

### Shell Script Integration
```bash
#!/bin/bash
# Generate application secrets

DB_PASSWORD=$(passgen -l 20 --safe-symbols --json | jq -r '.passwords[0]')
API_TOKEN=$(passgen token -l 32 --json | jq -r '.tokens[0]')
SESSION_ID=$(passgen hex -l 16 --json | jq -r '.hex_strings[0]')

cat > config.env << EOF
DB_PASSWORD=${DB_PASSWORD}
API_TOKEN=${API_TOKEN}
SESSION_ID=${SESSION_ID}
EOF
```

### Python Integration
```python
import subprocess
import json

def generate_password(length=16, safe_symbols=True):
    cmd = ["passgen", "-l", str(length), "--json"]
    if safe_symbols:
        cmd.append("--safe-symbols")
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    data = json.loads(result.stdout)
    return data["passwords"][0]

def generate_api_key():
    result = subprocess.run(["passgen", "token", "-l", "32", "--json"], 
                          capture_output=True, text=True)
    data = json.loads(result.stdout)
    return data["tokens"][0]
```

### Docker Secret Generation
```bash
# Generate secrets for Docker Compose
passgen -l 20 --safe-symbols | docker secret create db_password -
passgen token -l 32 --json | jq -r '.tokens[0]' | docker secret create api_key -
```

## Error Handling

### Exit Codes
- `0`: Success
- `1`: Error (invalid arguments, generation failed)

### Common Error Scenarios
```bash
# Invalid length
passgen -l 0
# Exit code: 1

# Invalid character set (no characters available)
passgen --no-upper --no-lower --no-digits --no-symbols
# Exit code: 1

# Invalid passphrase configuration
passgen passphrase -w 0
# Exit code: 1
```

### Validation Examples
```bash
# Check if command succeeded
if passgen -l 16 > /dev/null; then
  PASSWORD=$(passgen -l 16)
  echo "Generated: $PASSWORD"
else
  echo "Password generation failed"
  exit 1
fi

# Validate with JSON error handling
OUTPUT=$(passgen --custom-chars "" --json 2>/dev/null)
if [ $? -eq 0 ]; then
  PASSWORD=$(echo "$OUTPUT" | jq -r '.passwords[0]')
else
  echo "Generation failed with custom character set"
fi
```

## Performance Notes

- Single password generation: ~1ms
- Batch generation (100): ~10ms
- Strength analysis: ~1ms
- JSON output adds minimal overhead (~0.1ms)

## Tips for AI Agents

1. **Always use `--json`** for reliable parsing
2. **Validate exit codes** before processing output
3. **Use `jq`** for JSON extraction in shell contexts
4. **Batch generate** when you need multiple items
5. **Check entropy** for security requirements
6. **Use safe symbols** for system integration
7. **Consider passphrases** for human-readable passwords

## Dependencies

- **Python 3.8+**
- **click** (>=8.0.0) - CLI framework

No external API calls or network dependencies.