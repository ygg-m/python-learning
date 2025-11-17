import string
import socket
import dns.resolver
from pprint import pprint
from mock_data import emails_to_validate, ALLOWED_TLDS, DISPOSABLE_DOMAINS, ROLE_BASED_USERS, KNOWN_SPAM_DOMAINS

LOCAL_ALLOWED_CHARACTERS = set(string.ascii_letters + string.digits + "._%+-@")
DOMAIN_ALLOWED_CHARACTERS = set(string.ascii_letters + string.digits + ".-")
MAX_EMAIL_LENGTH = 254
MAX_LOCAL_LENGTH = 64
MAX_DOMAIN_LENGTH = 63


def validate_email(email):
    validations = {
        'email': email,
        'is_valid': True,
        'checks': {}
    }

    validations['checks']['Format: Contains exactly one @ symbol'] = check_at_symbol(email)
    validations['checks']['Format: Has characters before the @'] = check_char_at_local(email)
    validations['checks']['Format: Has characters after the @'] = check_char_at_domain(email)
    validations['checks']['Format: Domain contains at least one dot'] = check_domain_contains_one_dot(email)
    validations['checks']['Format: No spaces anywhere in the email'] = check_spaces(email)
    validations['checks']["Format: Doesn't start with a dot"] = check_dot_at_start(email)
    validations['checks']["Format: Doesn't end with a dot"] = check_dot_at_end(email)
    validations['checks']['Format: No consecutive dots (..)'] = check_consecutive_dots(email)
    validations['checks']['Format: Special characters are properly placed at local'] = check_special_char_placement(email)

    validations['checks']["Length: Total length doesn't exceed 254 characters"] = check_total_length(email)
    validations['checks']["Length: Local doesn't exceed 64 characters"] = check_local_length(email)
    validations['checks']["Length: Domain doesn't exceed 63 characters"] = check_domain_length(email)

    validations['checks']["Character: Local part uses allowed characters"] = check_local_allowed_char(email)
    validations['checks']["Character: Domain uses allowed characters"] = check_domain_allowed_char(email)
    validations['checks']["Character: No invalid special characters in either part"] = check_invalid_special_char(email)

    validations['checks']["Domain: Domain has a valid TLD"] = check_valid_tld(email)
    validations['checks']["Domain: TLD is at least 2 characters long"] = check_tld_length(email)
    validations['checks']["Domain: Domain doesn't start or end with a hyphen"] = check_hyphen_at_start_and_end(email)
    validations['checks']["Domain: Domain format looks realistic"] = check_realistic_domain(email)

    # DNS and MX record are commented for faster check
    # validations['checks']["Advanced: DNS lookup to verify domain exists"] = check_dns(email)
    # validations['checks']["Advanced: MX record check to confirm domain can receive emails"] = check_mx_record(email)
    validations['checks']["Advanced: Doesn't use disposable/temporary email"] = check_disposable_email(email)
    validations['checks']["Advanced: Doesn't use role-based email"] = check_role_based_email(email)



    validations['is_valid'] = all(validations['checks'].values())

    return validations

"""
Format & Structure Checks
"""
def check_at_symbol(email):
    # Contains exactly one @ symbol
    return email.count('@') == 1
def check_char_at_local(email):
    # Has characters before the @ (local part)
    return email.split('@', 1)[0] != ""
def check_char_at_domain(email):
    # Has characters after the @ (domain part)
    return email.split('@', 1)[-1] != ""
def check_domain_contains_one_dot(email):
    # Domain contains at least one dot
    return email.count('.') >= 1
def check_spaces(email):
    # No spaces anywhere in the email
    return email.count(' ') == 0
def check_dot_at_start(email):
    # Doesn't start with a dot
    return not email.startswith('.')
def check_dot_at_end(email):
    # Doesn't end with a dot
    return not email.endswith('.')
def check_consecutive_dots(email):
    # No consecutive dots (..)
    return email.count('..') == 0
def check_special_char_placement(email):
    # Special characters are properly placed (not at start/end of local part)
    local = email.split('@', 1)[0]
    if local != "":
        return local[0].isalpha() or local[0].isdigit() and local[-1].isalpha() or local[-1].isdigit()
    return False

"""
Length Checks
"""
def check_total_length(email):
    # Total length doesn't exceed 254 characters
    return len(email) <= MAX_EMAIL_LENGTH
def check_local_length(email):
    # Local part (before @) doesn't exceed 64 characters
    local = email.split('@', 1)[0]
    if local != "":
        return len(local) <= MAX_LOCAL_LENGTH
    return False
def check_domain_length(email):
    # Domain label doesn't exceed 63 characters
    domain = email.split('@', 1)[-1]
    return len(domain) <= MAX_DOMAIN_LENGTH

"""
Character Validations
"""
def check_local_allowed_char(email):
    # Local part uses allowed characters (letters, numbers, and special chars like . _ % + -)
    local = email.split('@', 1)[0]
    return all(c in LOCAL_ALLOWED_CHARACTERS for c in local)
def check_domain_allowed_char(email):
    # Domain uses allowed characters (letters, numbers, hyphens, dots)
    domain = email.split('@', 1)[-1]
    return all(c in DOMAIN_ALLOWED_CHARACTERS for c in domain)
def check_invalid_special_char(email):
    local = email.split('@', 1)[0]
    domain = email.split('@', 1)[-1]
    # No invalid special characters in either part
    return all(c in LOCAL_ALLOWED_CHARACTERS for c in local) and all(c in DOMAIN_ALLOWED_CHARACTERS for c in domain)

"""
Domain Validations
"""
def check_valid_tld(email):
    # Domain has a valid TLD (top-level domain like .com, .org)
    domain_tld = email.split('@', 1)[-1].rsplit('.', 1)[-1]
    return domain_tld in ALLOWED_TLDS
def check_tld_length(email):
    # TLD is at least 2 characters long
    domain_tld = email.split('@', 1)[-1].rsplit('.', 1)[-1]
    return len(domain_tld) >= 2
def check_hyphen_at_start_and_end(email):
    # Domain doesn't start or end with a hyphen
    domain = email.split('@', 1)[-1]
    return not domain.startswith('-') and not domain.endswith('-')
def check_realistic_domain(email):
    # Domain format looks realistic (not just numbers or invalid patterns)
    if "@" not in email:
        return False    
    
    domain = email.split('@', 1)[-1]
    domain_tld = domain.rsplit('.', 1)

    if '.' not in domain:
        return False
    
    if ".." in domain:
        return False
    
    if not all(c in DOMAIN_ALLOWED_CHARACTERS for c in domain):
        return False
    
    if domain[0] in ".-" or domain[-1] in ".-":
        return False
    
    if len(domain_tld) != 2:
        return False

    if not domain_tld[-1].isalpha() or len(domain_tld[-1]) < 2:
        return False

    return True


"""
Advanced Validations (optional but recommended):
"""
def check_dns(email):
    # DNS lookup to verify domain exists
    domain = email.split('@', 1)[-1]
    try:
        socket.getaddrinfo(domain, None)
        return True
    except socket.gaierror:
        return False
def check_mx_record(email):
    # MX record check to confirm domain can receive emails
    domain = email.split('@', 1)[-1]

    try:
        dns.resolver.resolve(domain, "MX")
        return True
    except:
        try:
            dns.resolver.resolve(domain, 'A')
            return True
        except:
            return False
def check_disposable_email(email):
    # Doesn't use disposable/temporary email
    domain = email.split('@', 1)[-1]
    return not domain in DISPOSABLE_DOMAINS
def check_role_based_email(email):
    # Doesn't use role-based email (info@, admin@, noreply@)
    local = email.split('@', 1)[0]
    return not local in ROLE_BASED_USERS
def check_known_spam_domain(email):
    # Check against known invalid or spam domains
    domain = email.split('@', 1)[0]
    return not domain in KNOWN_SPAM_DOMAINS

# Not worth to add the below for now, but it's interesting to consider it

# def check_typo_for_common_domains(emails):
    # Typo detection for common domains (gmial.com → gmail.com)
    # return

# """
# Security Validations
# """
# def check_sql_injection_pattern(email):
#     # Check for SQL injection patterns
#     return
# def check_xss_attempt(email):
#     # Validate against XSS attempts
#     return
# def check_excessively_long_email(email):
#     # Ensure email isn't excessively long (DoS prevention)
#     return


def main():
    for email in emails_to_validate:
        pprint(validate_email(email))
    return

if __name__ == "__main__":
    main()
    