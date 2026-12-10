1) Flash de sd kaart met Raspberry pi imager 2
1.Device: <jouw device>
2.OS: Raspberry Pi OS 64-bit
3.Storage: je SD-kaart
4. Customisation
-Hostname: pi-jesse
-User: student
-Wi-Fi: bletchley
-Remote access: Enable SSH -> plak je id_ed25519.pub erin
5.Write

2) ssh op de Raspberry door het commando ssh student@<ip-adres>
192.168.50.182 (lokaal) 10.150.242.108(bletchly)

3) update & install
sudo apt update
sudo apt install -y git           # git staat niet op Raspberry Pi OS Lite
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker student
exit                              # en opnieuw inloggen
docker run hello-world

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

