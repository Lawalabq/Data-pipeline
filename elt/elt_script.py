from json import load
import subprocess
import time

def wait_for_postgres(host,max_retries=5,delay_seconds=5):
    retries=0
    while retries<max_retries:
        try:
            result = subprocess.run(
                ['pg_isready', '-h',host],check=True,capture_output=True,text=True)
            if 'accepting connections' in result.stdout:
                print('Successufully connected to Postgres')
                return True

        except subprocess.CalledProcessError as e:
            print(f"Error conneting to postgres: {e}")
            retries +=1
            print(f"Retrying in {delay_seconds} Attempt {retries}/{max_retries}")
            time.sleep(delay_seconds)
    return False


if not wait_for_postgres(host="source_postgres"):
    exit(1)

print("Starting ELT Script")

# using dump files

source_config ={
    'dbname':'source_db',
    'user': "postgres",
    'password' : 'secret',
    'host': 'source_postgres'

}

destination_config ={
    'dbname':'destination_db',
    'user': "postgres",
    'password' : 'secret',
    'host': 'destination_postgres'

}

dump_command = [
    'pg_dump',
    '-h', source_config['host'],
    '-U', source_config['user'],
    '-d', source_config['dbname'],
    '-f', 'data_dump.sql',

]
    




try:

    subprocess_env = dict(PGPASSWORD =source_config['password'])

    subprocess.run(dump_command,env=subprocess_env,check=True)

except subprocess.CalledProcessError as e :
    print(f"Command: {e.cmd}")
    print(f"Return Code: {e.returncode}")
    
    # Print the critical error output from pg_dump
    if e.stderr:
        print(f"Stderr Output:n{e.stderr}")
    else:
        print("No diagnostic output recorded in stderr.")
        
    if e.stdout:
        print(f"Stdout Output:n{e.stdout}")
 
    # Ensure the container exits with the failure status
    exit(1)

load_command = [
    'psql',
    '-h', destination_config['host'],
    '-U', destination_config['user'],
    '-d', destination_config['dbname'],
    '-a', '-f', 'data_dump.sql'
]


subprocess_env = dict(PGPASSWORD =destination_config['password'])

subprocess.run(load_command,env=subprocess_env,check=True)

print("Ending ELT Script")
