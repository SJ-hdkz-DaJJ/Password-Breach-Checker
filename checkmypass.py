import requests  # Allows Python to make HTTP requests to the API.
import hashlib   # Provides hashing algorithms, including SHA-1.
import sys       # Allows access to command-line arguments.

def request_api_data(query_char):

    # Build the API URL using the first five characters of the hash.
    url = 'https://api.pwnedpasswords.com/range/' + query_char

    # Send a GET request to retrieve the matching hash information.
    res = requests.get(url)

    # HTTP status code 200 indicates that the request was successful.
    if res.status_code != 200:
        raise RuntimeError(
            f'Error fetching: {res.status_code}, check the API and try again'
        )
    return res

def get_password_leaks_count(hashes, hash_to_check):

    # Split each response line into two parts:
    # The remaining hash suffix.
    # The number of times that hash appeared in breaches.
    hashes = (line.split(':') for line in hashes.text.splitlines())

    # Compare each returned hash suffix with the suffix we are checking.
    for h, count in hashes:
        if h == hash_to_check:
            return int(count)
    return 0

def pwned_api_check(password):

    # Convert the password into a SHA-1 hash.
    # UTF-8 encoding converts the password into bytes before hashing.
    # Uppercase formatting ensures consistency with the API response.
    sha1password = hashlib.sha1(
        password.encode('utf-8')
    ).hexdigest().upper()

    # Divide the hash into two sections:
    # first5_char: The first five characters sent to the API.
    # tail: The remaining characters kept for local comparison.
    first5_char, tail = sha1password[:5], sha1password[5:]

    # Request the matching hash range from the API.
    response = request_api_data(first5_char)

    # Compare the returned hash suffixes against our remaining hash.
    # The password itself is never sent to the API.
    return get_password_leaks_count(response, tail)

def main(args):
    # Loop through each password supplied by the user.
    for password in args:
        # Check whether the password appears in known data breaches.
        count = pwned_api_check(password)
        if count:
            print(
                f'This password was found {count} times in known breaches.'
                'you should probably change your password!'
            )
        else:
            print(f'{password} was NOT found. Carry on!')
    return 'done!'

if __name__ == '__main__':

    # sys.argv contains the command-line arguments.
    # sys.argv[0] is the script filename, so [1:] excludes it.
    # The remaining arguments are passed to main() for processing.
    sys.exit(main(sys.argv[1:]))