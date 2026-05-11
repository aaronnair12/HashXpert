'''Importing Built-In Libraries'''

#argparse - used for user options
import argparse 

#hashlib - used for hashing
import hashlib

#logging - used for log messages
import logging

#sys - used for system commands (sys.exit())
import sys       

'''Defining Functions''' 

def bannerMessage():
    
    '''
    
    bannerMessage() function - Prints the warning banner at execution.
    
    '''

    print()
    print(r'+-----------------------------------------------------------------------------------+')
    print(r'|                                                                                   |')
    print(r'|                                                                                   |')
    print(r'|                                                                                   |')
    print(r'|                  _   _           _    __  __                _                     |')
    print(r'|                 | | | | __ _ ___| |__ \ \/ /_ __   ___ _ __| |_                   |')
    print(r"|                 | |_| |/ _` / __| '_ \ \  /| '_ \ / _ \ '__| __|                  |")
    print(r'|                 |  _  | (_| \__ \ | | |/  \| |_) |  __/ |  | |_                   |')
    print(r'|                 |_| |_|\__,_|___/_| |_/_/\_\ .__/ \___|_|   \__|                  |')
    print(r'|                                            |_|                                    |')
    print(r'|                                                                                   |')
    print(r'|                                      WARNING                                      |')
    print(r'|                                                                                   |')
    print(r'|              THIS SCRIPT IS FOR EDUCATIONAL AND ETHICAL PURPOSES ONLY             |')
    print(r'|                                                                                   |')
    print(r'|                       Author: https://github.com/aaronnail12                      |')
    print(r'|                                                                                   |')
    print(r'|                                                                                   |')
    print(r'+-----------------------------------------------------------------------------------+')
    print()

def collectHashes(file) -> list:

    '''
    
    collectHashes() function - Opens the input file, collects the hashes, and returns the collected hashes in a list.

        - 'file' parameter is the path to the input file provided by the user via the '-f' argument

        - Returns a list of hashes and the total count of hashes collected
    
    '''

    try:

        logging.info(f'Opening input file.')

        #Open the input file and read all lines into the variable 'content'
        with open(file, 'r') as f:

            content = f.readlines()

        logging.info(f'Collected hashes.')

        #Return the list of hashes and the total number of hashes
        return content, len(content)
    
    except FileNotFoundError:

        logging.error(f'Input file "{file}" not found.')
        sys.exit()

    except PermissionError:

        logging.error(f'Permission denied when opening input file "{file}".')
        sys.exit()

    except Exception as e:

        logging.error(f'Error has occurred: {e}')
        sys.exit()


def loadWordlist(wordlist: str) -> list:

    '''

    loadWordlist() function - Reads the wordlist file into memory once and returns it as a list of stripped words.

        - 'wordlist' parameter is the path to the wordlist file provided by the user via the '-w' argument

        - Returns a list of words from the wordlist

        - Loading once avoids re-opening the file for every hash, which is a significant performance improvement
          when cracking multiple hashes against a large wordlist (e.g. rockyou.txt)

    '''

    try:

        logging.info(f'Loading wordlist into memory.')

        with open(wordlist, 'r', encoding='utf-8', errors='ignore') as f:

            words = [line.strip() for line in f]

        logging.info(f'Wordlist loaded ({len(words):,} words).')

        return words

    except FileNotFoundError:

        logging.error(f'Wordlist file "{wordlist}" not found.')
        sys.exit()

    except PermissionError:

        logging.error(f'Permission denied when opening wordlist "{wordlist}".')
        sys.exit()

    except Exception as e:

        logging.error(f'Error loading wordlist: {e}')
        sys.exit()


def crackHashes(algorithm: str, hashes: list, words: list, front_salt=None, end_salt=None) -> list:

    '''

    crackHashes() function - Attempts to crack each hash in the provided list by comparing it against hashed words from the wordlist.

        - 'algorithm' parameter is the hashing algorithm to use (e.g. md5, sha256)

        - 'hashes' parameter is the list of hashes collected from the input file

        - 'words' parameter is the wordlist already loaded into memory via loadWordlist()

        - 'front_salt' parameter is an optional salt to prepend to each word before hashing

        - 'end_salt' parameter is an optional salt to append to each word before hashing

        - For each hash, the wordlist is iterated through:

            - Each word is salted (if applicable) and hashed using the provided algorithm

            - If the hash of the word matches the given hash, it is recorded as cracked

            - If no match is found after the full wordlist is exhausted, the hash is recorded as not cracked

        - Returns the list of cracked hash/password pairs, the count of cracked hashes, and the count of uncracked hashes

    '''

    try:

        #List to hold successfully cracked (hash, password) pairs
        cracked_hashes = []

        #Counter for successfully cracked hashes
        cracked = 0

        #Counter for hashes not found in the wordlist
        not_cracked = 0

        #Iterate through each hash in the provided list
        for i in hashes:

            #Strip whitespace/newline characters from the hash
            givenHash = i.strip()

            #Flag to track whether this hash was cracked
            hash_cracked = False

            #Iterate through each word in the already-loaded wordlist
            for word in words:

                #Apply salting based on which salt arguments were provided
                salted_word = word

                if front_salt is not None and end_salt is not None:

                    #Both front and end salts provided - prepend and append
                    salted_word = front_salt + word + end_salt

                elif front_salt is not None:

                    #Only front salt provided - prepend to word
                    salted_word = front_salt + word

                elif end_salt is not None:

                    #Only end salt provided - append to word
                    salted_word = word + end_salt

                #Create a new hash object using the provided algorithm
                wordlistPassword = hashlib.new(algorithm)

                #Hash the (salted) word
                wordlistPassword.update(salted_word.encode())

                #Compare the hash of the salted word against the given hash
                if givenHash == wordlistPassword.hexdigest():

                    logging.info(f'Hash "{givenHash}" Cracked.')

                    cracked += 1

                    #Store the original (unsalted) word alongside the hash
                    cracked_hashes.append((givenHash, word))

                    hash_cracked = True

                    break

            if not hash_cracked:

                #The hash was not found in the wordlist
                logging.info(f'Hash "{givenHash}" Not Found in Wordlist.')

                not_cracked += 1

        #Return the cracked pairs and both counters
        return cracked_hashes, cracked, not_cracked
    
    except ValueError:

        #Raised by hashlib.new() if the provided algorithm name is not supported
        logging.error(f'Provided hash algorithm "{algorithm}" is not supported.')
        sys.exit()

    except Exception as e:

        logging.error(f'Error occurred: {e}')
        sys.exit()

def displayResults(crackedHashes: list, successful: int, failed: int, totalHashes: int) -> None:

    '''
    
    displayResults() function - Prints the cracked hashes and a summary to the terminal.

        - 'crackedHashes' parameter is the list of cracked (hash, password) pairs returned from crackHashes()

        - 'successful' parameter is the count of successfully cracked hashes

        - 'failed' parameter is the count of hashes not found in the wordlist

        - 'totalHashes' parameter is the total number of hashes from the input file
    
    '''

    try:

        #Print the cracked hashes section header
        print(f'\n                           Cracked Hashes                           ')
        print(f'--------------------------------------------------------------------\n')

        #Print each cracked hash alongside its corresponding plaintext password
        for hash, password in crackedHashes:

            print(f'{hash}: {password}')

        print(f'\n--------------------------------------------------------------------')

        print()

        #Print the summary of results
        print(f'======== SUMMARY ========')
        print(f'Total Hashes: {totalHashes}')
        print(f'Cracked: {successful}')
        print(f'Uncracked: {failed}')
        print(f'=========================')
        print()

    except Exception as e:

        logging.error(f'Error has occurred: {e}')

def writeToFile(crackedHashes: list) -> None:

    '''
    
    writeToFile() function - Writes the cracked hash/password pairs to a file named "CrackedHashes.txt" in the current directory.

        - 'crackedHashes' parameter is the list of cracked (hash, password) pairs returned from crackHashes()
    
    '''

    try:

        logging.info(f'Writing results to file "CrackedHashes.txt".')

        #Open (or create) the output file and write each cracked hash/password pair
        with open('CrackedHashes.txt', 'w') as f:

            for hash, password in crackedHashes:

                f.write(f'{hash}: {password}\n')

        logging.info(f'All results written to file "CrackedHashes.txt".')
        logging.info(f'The file will be located in your current directory.\n')

        logging.info(f'Script execution complete.')

    except Exception as e:

        logging.error(f'Error has occurred: {e}')

def main() -> None:

    '''
    
    main() function - Entry point of the script. Handles argument parsing, logging setup, and orchestrates the hash cracking workflow.

        - Defines and parses all command-line arguments using argparse

        - Configures logging based on whether verbose mode is enabled

        - Calls collectHashes(), loadWordlist(), crackHashes(), and displayResults() in sequence

        - Prompts the user after results are displayed to optionally write output to a file via writeToFile()
    
    '''

    try:

        '''Configuring Argument Parser'''

        options = argparse.ArgumentParser(description='Cracking Hashes')

        #Required argument - hashing algorithm to use (e.g. md5, sha1, sha256)
        options.add_argument('-a', '--algorithm', type=str, required=True, help='Hash Algorithm of Provided Hash(es)')

        #Required argument - path to the input file containing the hashes to crack
        options.add_argument('-f', '--file', type=str, required=True, help='Input Text File Containing the Hash(es)')

        #Required argument - path to the wordlist file to use for cracking
        options.add_argument('-w', '--wordlist', type=str, required=True, help='Provided Wordlist')

        #Optional argument - salt to prepend to each wordlist word before hashing
        options.add_argument('-sF', '--saltFront', dest='salt_front', type=str, required=False, help='(Optional) Salt to be Added to Front of Each Word in Wordlist')

        #Optional argument - salt to append to each wordlist word before hashing
        options.add_argument('-sE', '--saltEnd', dest='salt_end', type=str, required=False, help='(Optional) Salt to be Added to End of Each Word in Wordlist')

        #Optional flag - enables verbose logging output to the terminal
        options.add_argument('-v', '--verbose', required=False, action='store_true', help='(Optional) Enable Verbose Mode')

        args = options.parse_args()

        '''Configuring Logging'''

        if args.verbose:

            #Verbose mode enabled - show INFO level logs and above in the terminal
            logging.basicConfig(level=logging.INFO, format='%(levelname)s-%(asctime)s: %(message)s')

        else:

            #Verbose mode disabled - only show CRITICAL level logs (effectively silent)
            logging.basicConfig(level=logging.CRITICAL, format='%(levelname)s-%(asctime)s: %(message)s')

        #Print the warning banner
        bannerMessage()

        '''Collecting Hashes and Loading Wordlist'''

        logging.info(f'Collecting hash(es) from input file.')

        #Collect all hashes from the input file and store the list and total count
        hashes, numHashes = collectHashes(args.file)

        #Load the wordlist into memory once - avoids re-reading the file for every hash
        words = loadWordlist(args.wordlist)

        '''Cracking Hashes'''

        logging.info(f'Attempting to crack hash(es).')
        logging.info(f'Using hash algorithm "{args.algorithm}".')

        if args.salt_front and args.salt_end:
            logging.info(f'Implementing salt "{args.salt_front}" at the beginning and "{args.salt_end}" at the end of each word.')

        elif args.salt_front:
            logging.info(f'Implementing salt "{args.salt_front}" at the beginning of each word.')

        elif args.salt_end:
            logging.info(f'Implementing salt "{args.salt_end}" at the end of each word.')

        else:
            logging.info(f'Implementing no salt.')

        #Crack hashes - salt arguments default to None if not provided, crackHashes() handles all cases
        crackedlist, crackedNum, noncrackedNum = crackHashes(args.algorithm, hashes, words, args.salt_front, args.salt_end)

        displayResults(crackedlist, crackedNum, noncrackedNum, numHashes)

        '''Prompting User to Save Results'''

        #Loop until a valid response is given
        while True:

            writeFile = str(input(f'Would you like the results to be written to a file? (Y/N): '))

            #If the user confirms - write the results to a file
            if writeFile.upper() == 'Y' or writeFile.upper() == 'YES':

                writeToFile(crackedlist)

                logging.info(f'Script execution complete.')

                print()

                break

            #If the user declines - exit without writing to a file
            elif writeFile.upper() == 'N' or writeFile.upper() == 'NO':

                logging.info(f'Script execution complete.')

                print()

                break

            else:

                #Invalid input - prompt the user again
                logging.error(f'Invalid Input.')

    except Exception as e:

        logging.error(f'{e}')
        sys.exit()

if __name__ == '__main__':

    main()