Q 1.What's the version of pip in the image?

25.3
24.3.1
24.2.1
23.3.1

Sol: 
docker run -it --entrypoint=bash python:3.13
pip -V

Answer: 25.3

Q 2.Given the following docker-compose.yaml, what is the hostname and port that pgadmin should use to connect to the postgres database?

Sol:
db:5432

Question 3. Counting short trips
For the trips in November 2025 (lpep_pickup_datetime between '2025-11-01' and '2025-12-01', exclusive of the upper bound), how many trips had a trip_distance of less than or equal to 1 mile?

7,853
8,007
8,254
8,421

Sol: 8,007
To be run in pgadmin:
select count(1) from green_tripdata 
where lpep_pickup_datetime >= '2025-11-01' and lpep_pickup_datetime<'2025-12-01'
and trip_distance<=1;

Question 4. Longest trip for each day
Which was the pick up day with the longest trip distance? Only consider trips with trip_distance less than 100 miles (to exclude data errors).

Use the pick up time for your calculations.

2025-11-14
2025-11-20
2025-11-23
2025-11-25

Sol: 2025-11-14

select * from green_tripdata where trip_distance<100 order by trip_distance DESC limit 1 ;

Question 5. Biggest pickup zone
Which was the pickup zone with the largest total_amount (sum of all trips) on November 18th, 2025?

East Harlem North
East Harlem South
Morningside Heights
Forest Hills

Sol: East Harlem North

select * from 
(select  "Zone" ,sum(fare_amount) total from green_tripdata trip
join taxi_zone_lookup zon 
on trip."PULocationID"= zon."LocationID" 
group by "Zone" )t
order by total desc

Question 6. Largest tip
For the passengers picked up in the zone named "East Harlem North" in November 2025, which was the drop off zone that had the largest tip?

Note: it's tip , not trip. We need the name of the zone, not the ID.

JFK Airport
Yorkville West
East Harlem North
LaGuardia Airport

Sol: Yorkville West

select  dzone."Zone" from green_tripdata trip
join taxi_zone_lookup lzone on trip."PULocationID"= lzone."LocationID" 
join taxi_zone_lookup dzone on trip."DOLocationID"= dzone."LocationID" 
where lzone."Zone"='East Harlem North'
and EXTRACT(YEAR FROM lpep_pickup_datetime)=2025
AND EXTRACT(MONTH FROM lpep_pickup_datetime)=11
order by tip_amount desc
limit 1;






