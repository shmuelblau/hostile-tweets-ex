
cd ./
docker build -t shmuelblau/my-server:1 ../.
docker push shmuelblau/my-server:1


oc apply -f ../infra/mongoDB.yml
oc apply -f mongoDB-service.yml
oc apply -f server.yml
oc apply -f server-service.yml

