import pandas as pd 
from sqlalchemy import create_engine
import click




@click.command()
@click.option('--pg-user', default='root', help='PostgreSQL user')
@click.option('--pg-pass', default='root', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='ny_taxi', help='PostgreSQL database name')
# @click.option('--target-table', default='yellow_taxi_data', help='Target table name')


def run(pg_user, pg_pass, pg_host, pg_port, pg_db):
    trip_url='https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2025-11.parquet'
    zone_url='https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv'
    df_trip= pd.read_parquet(trip_url)
    df_zone= pd.read_csv(zone_url)

    engine= create_engine(f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')
    df_trip.to_sql(name='green_tripdata', con=engine, if_exists='replace')
    df_zone.to_sql(name='taxi_zone_lookup', con=engine, if_exists='replace')

if __name__ == '__main__':
    run()   



