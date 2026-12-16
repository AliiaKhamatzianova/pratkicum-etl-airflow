UPDATE_VERSION_QUERY = """INSERT INTO meta.table_info (version)
                          VALUES (%s)"""

def run_migration(**kwargs):
    current_version = get_db_version()
    for file in sorted(Path(MIGRATION_FOLDER).glob('*.sql')):
        version = int(file.stem)
        if current_version is None or version > int(current_version):
            print('Updating database to version: ', version)
            query = get_sql_query_from_file(file)
            print('executing query \n', query)
            execute_postgres_query(query=query)
            print('updating versions in metadata...')
            execute_postgres_query(query=UPDATE_VERSION_QUERY, params=[version])
            print('done') 
