# 🔓🔑 **HashXpert** 🔓🔑
A command-line Python tool for cracking password hashes using a wordlist. This project allows users to provide a list of hashes and attempt to crack them by comparing each hash against wordlist entries. Optional salting support allows for more advanced cracking scenarios. Built for educational and ethical use only.

## ⭐ **Features**
- **Hash Cracking:** Attempts to crack one or more hashes from an input file using a provided wordlist.
- **Algorithm Support:** Supports any hashing algorithm available in Python's `hashlib` library (e.g. MD5, SHA1, SHA256, SHA512).
- **Salting:** Optional front and/or end salt support to handle salted hashes.
- **Summary:** Displays a results table and a summary (total hashes, cracked, uncracked) after each run.
- **Output:** Option to write cracked hash/password pairs to a file (`CrackedHashes.txt`).
- **Verbose Mode:** Optional verbose flag to display live logging output during execution.

## 🧠 **Cracking Logic**

For each hash in the input file, HashXpert iterates through every word in the provided wordlist. Each word is optionally salted, then hashed using the specified algorithm. If the resulting hash matches the given hash, it is recorded as cracked.

~~~
#Input File Example (hashes.txt)
5f4dcc3b5aa765d61d8327deb882cf99
482c811da5d5b4bc6d497ffa98491e38

#Example Command
python HashXpert.py -a md5 -f hashes.txt -w wordlist.txt

#Cracking Process (per hash, per word)
word = "password"  →  md5("password")  →  5f4dcc3b5aa765d61d8327deb882cf99  ✓  CRACKED
~~~

### 🧂 Salting

If the original passwords were salted before hashing, the `-sF` and/or `-sE` flags can be used to prepend or append a salt to each wordlist word before hashing.

~~~
#Example - Front Salt
python HashXpert.py -a sha256 -f hashes.txt -w wordlist.txt -sF "abc123"

#Word becomes: "abc123" + "password" = "abc123password"  →  then hashed

#Example - End Salt
python HashXpert.py -a sha256 -f hashes.txt -w wordlist.txt -sE "xyz"

#Word becomes: "password" + "xyz" = "passwordxyz"  →  then hashed

#Example - Both Salts
python HashXpert.py -a sha256 -f hashes.txt -w wordlist.txt -sF "abc" -sE "xyz"

#Word becomes: "abc" + "password" + "xyz" = "abcpasswordxyz"  →  then hashed
~~~

## 🚩 **Arguments**

| Argument | Long Form | Required | Description |
|---|---|---|---|
| `-a` | `--algorithm` | ✅ Yes | Hashing algorithm to use (e.g. `md5`, `sha1`, `sha256`) |
| `-f` | `--file` | ✅ Yes | Path to the input file containing the hash(es) |
| `-w` | `--wordlist` | ✅ Yes | Path to the wordlist file |
| `-sF` | `--saltFront` | ❌ No | Salt to prepend to each word before hashing |
| `-sE` | `--saltEnd` | ❌ No | Salt to append to each word before hashing |
| `-v` | `--verbose` | ❌ No | Enable verbose logging output |

## 🔗 **Dependencies**

### 🖥️ Python 3.10 or newer and pip

#### Windows Python Install (Easier to install from the Python [site](https://www.python.org/downloads/)):
~~~
#Install Python using winget (Windows Package Manager)
winget install Python.Python.3

#Verify Python installation
python --version

#Verify pip installation
pip --version
~~~

#### macOS Python Install:
~~~
#Python install
brew install python

#Verify installation
python3 --version

#Verify pip installation
pip3 --version
~~~

#### Ubuntu/Debian/Kali Linux Python Install:
~~~
#Update package lists
sudo apt update

#Install Python 3 and pip
sudo apt install python3 python3-pip

#Verify Python and pip installation
python3 --version
pip3 --version
~~~

#### Fedora/Red Hat/CentOS Linux Python Install:
~~~
#Install Python 3 and pip
sudo dnf install python3 python3-pip

#Verify Python and pip installation
python3 --version
pip3 --version
~~~

### 📦 Built-In Python Libraries (No install required):
- [_argparse_](https://docs.python.org/3/library/argparse.html) : Argparse - For handling command-line arguments.
- [_hashlib_](https://docs.python.org/3/library/hashlib.html) : Hashlib - For hashing wordlist words and comparing against provided hashes.
- [_logging_](https://docs.python.org/3/library/logging.html) : Logging - For verbose logging output.
- [_sys_](https://docs.python.org/3/library/sys.html) : System - For the use of sys.exit().

> ℹ️ No third-party libraries are required. HashXpert runs entirely on Python's built-in standard library.

## 🔧 **Setup Instructions**

### (Option 1️⃣) - Download as a ZIP:

1. Click the green ***Code*** button at the top of the repository

2. Select ***Download ZIP***

### (Option 2️⃣) - Clone the Repository (Requires Git):

1. Execute the following command in your terminal
~~~
git clone https://github.com/aaronnair12/HashXpert.git
~~~

## 📘 **Tutorial**

#### 1. Verify that all [Dependencies](#🔗-dependencies) are met

#### 2. Prepare your input file

Create a plain `.txt` file with one hash per line:
~~~
5f4dcc3b5aa765d61d8327deb882cf99
482c811da5d5b4bc6d497ffa98491e38
~~~

#### 3. Run `HashXpert.py` with the required arguments

~~~
python HashXpert.py -a md5 -f hashes.txt -w wordlist.txt
~~~

#### 4. View the results

HashXpert will display all cracked hashes and a summary in the terminal:

~~~
                           Cracked Hashes
--------------------------------------------------------------------

5f4dcc3b5aa765d61d8327deb882cf99: password
482c811da5d5b4bc6d497ffa98491e38: password123

--------------------------------------------------------------------

======== SUMMARY ========
Total Hashes: 2
Cracked: 2
Uncracked: 0
=========================
~~~

#### 5. (Optional) Save results to a file

When prompted, enter `Y` to write the cracked pairs to `CrackedHashes.txt` in your current directory.

~~~
Would you like the results to be written to a file? (Y/N): Y
~~~

#### 6. (Optional) Enable verbose mode with `-v` to see live logging during execution

~~~
python HashXpert.py -a md5 -f hashes.txt -w wordlist.txt -v
~~~

## 🔍 **Supported Algorithms**

HashXpert supports any algorithm available in Python's `hashlib` library. Common examples include:

| Algorithm | Flag Value |
|---|---|
| MD5 | `md5` |
| SHA-1 | `sha1` |
| SHA-224 | `sha224` |
| SHA-256 | `sha256` |
| SHA-384 | `sha384` |
| SHA-512 | `sha512` |

To view all algorithms supported on your system, run the following in a Python shell:
~~~
import hashlib
print(hashlib.algorithms_guaranteed)
~~~

## 📝 **Wordlists**

HashXpert requires a wordlist to crack hashes — it does not include one. Some popular wordlist resources include:

- [**rockyou.txt**](https://github.com/brannondorsey/naive-hashcat/releases/download/data/rockyou.txt) : One of the most well-known and widely used wordlists, containing over 14 million real-world passwords from the 2009 RockYou data breach. A go-to starting point for hash cracking.
- [**SecLists**](https://github.com/danielmiessler/SecLists) : A large collection of wordlists for various use cases, including passwords, usernames, and more. A great resource for more targeted cracking scenarios.

## ⚠️ **Disclaimer**

HashXpert is intended for **educational and ethical purposes only**. Only use this tool on hashes you own or have explicit permission to test. Unauthorized use against systems or data you do not own is illegal and unethical.

## 📜 **License**
This project is licensed under the MIT License - see the [License](LICENSE) file for details.
