1) Flash de sd kaart met Raspberry pi imager 2
1. Device: <jouw device>
2. OS: Raspberry Pi OS 64-bit
3. Storage: je SD-kaart
4. Customisation
-Hostname: pi-jesse
-User: student
-Wi-Fi: bletchley
-Remote access: Enable SSH -> plak je id_ed25519.pub erin
5.Write

2) ssh op de Raspberry door het commando ssh student@<ip-adres>
192.168.50.182 (lokaal) 10.150.242.108(bletchly)

3) update & install docker
sudo apt update
sudo apt install -y git           # git staat niet op Raspberry Pi OS Lite
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker student
exit                              # en opnieuw inloggen
docker run hello-world            #testen ofdat docker is geïnstaleerd

4) vanuit pagolin ssh doen Private Resources -> Add Resource
btr0dst34ziycjd // u26xtwprpk3xm78qchahf5o7zo77ogdhl798outpoqgck85z
-Volg eerst de stappen om een site te maken en zorg dat die online staat.
-dan bij private resources:
1.Name ssh-pi
2.Type Host
3.Site: je Pi
4.Destination: 172.17.0.1
5.Alias: pi.internal
6.Port Restrictions: TCP Custom 22, UDP blocked
7.Create Resource

Download en installeer de pangolin app en meld je aan. Daarna kan je ssh'en als je pangolinapp verbonden is met je account.

5) nginx server aanmaken
1. compose.yaml code toevoegen: (in compose/compose.yaml)
services:
  web:
    image: nginx
    ports:
      - "8080:80"
    volumes:
      - ./site:/usr/share/nginx/html:ro
    restart: unless-stopped
2. site aanmaken
compose/site/index.html
3. docker compose up -d
4. docker compose ps    #status controleren

6) mosquitto toevoegen
1. mappenstructuur aanmaken
compose/
├── compose.yaml
├── site/
└── mosquitto/
    ├── config/
    │   ├── mosquitto.conf
    │   └── acl
    └── data/       ← maakt Mosquitto zelf
2. config/mosquitto.conf invullen:
listener 1883
allow_anonymous false
password_file /mosquitto/data/passwd
acl_file /mosquitto/config/acl

persistence true
persistence_location /mosquitto/data/
log_dest stdout
3. compose.yaml bijvullen:
mosquitto:
image: eclipse-mosquitto:2.1-alpine
ports:
    - "1883:1883"
volumes:
    - ./mosquitto/config:/mosquitto/config:ro
    - ./mosquitto/data:/mosquitto/data
restart: unless-stopped
4. gebruiker aanmaken
docker compose run --rm mosquitto mosquitto_passwd -c /mosquitto/data/passwd sensor
5. docker compose up -d
6. docker compose ps

6) optioneel .gitignore aanmaken met .env wachtwoorden
7) nodered toevoegen: nodered luistert lokaal dus gebruik een tunnel: in een nieuwe terminal
ssh -L 1880:127.0.0.1:1880 student@<ip-van-je-vm>
1. map aanmaken notered/
2. compose.yaml aanpassen
  nodered:
    image: nodered/node-red:5.0
    user: "1001:1001"
    ports:
      - "127.0.0.1:1880:1880"
    volumes:
      - ./nodered:/data
    depends_on:
      - mosquitto
    restart: unless-stopped
3. docker compose up -d
4. ga naar http://localhost:1880/ op je webbrowser

8) influxdb toevoegen
1. map aanmaken
2. compose toevoegen
  influxdb:
    image: influxdb:2.9
    ports:
      - "127.0.0.1:8086:8086"
    environment:
      DOCKER_INFLUXDB_INIT_MODE: setup
      DOCKER_INFLUXDB_INIT_USERNAME: admin
      DOCKER_INFLUXDB_INIT_PASSWORD: ${INFLUXDB_WACHTWOORD}
      DOCKER_INFLUXDB_INIT_ORG: iot
      DOCKER_INFLUXDB_INIT_BUCKET: energie
    volumes:
      - influxdb-data:/var/lib/influxdb2
      - influxdb-config:/etc/influxdb2
    restart: unless-stopped
3. voeg ook volumes toe
volumes:
  influxdb-data:
  influxdb-config:
4. login op webbrowser http://localhost:8086/
voor influx moet je een token genereren de mijne is:
yYK8dCTFZtHBvIKPxh4DOW_AMCW5iT_1UG-Ljte9uYbX4XfjgeiEYwYQKDjLJUf4d7QPo36swj5TSW8loTJtsA==

9) ESP32 zendt mqtt-bericht naar NodeRed 
1. upload code naar ESP32 via seriële verbinding
2. de code stuurt een mqtt-bericht op topic sensor/dht11

10) NodeRed flow maken
1. verbind een mqtt-in NODE en vul in het volgende:
  server: 10.150.242.108:1883
  topic: sensor/dht11
  qos: 1
  output: auto-detect
2. Ik heb twee metingen temperatuur in °C en luchtvochtigheid in %
  maak twee function blokken.
  in de eerste voeg js toe:
msg.topic = "temperature";
msg.payload = msg.payload.temperature;

return msg;

  in de tweede voeg js toe:
msg.topic = "humidity";
msg.payload = msg.payload.humidity;

return msg;

verbind ze met een debug en kijk ofdat je de data ontvangt. Je zou twee debugs nodig hebben en je krijgt een resultaat zoals: 

17-12-2026, 11:36:04node: debug 1
temperature : msg.payload : number
23
17-12-2026, 11:36:04node: debug 2
humidity : msg.payload : number
43