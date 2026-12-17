9/12 iot datalab

Vandaag maak ik de Raspberry pi klaar voor gebruik. Ik flash de sd-kaart met Debian 13 Trixie. Gebruik hiervoor Raspberry imager 2. Ssh met het ip-adres in terminal. Je kan nu op je raspberry ssh'en.
Ook installeer ik git en docker op de Raspberry Pi.
Nu wil ik ook vanop afstand op de Raspberry pi kunnen bereiken met ssh. Hiervoor gebruiken we Pagolin. Ik heb de stappen gevolgt en kreeg het niet aan het werk.

10/12 iot datalab

Nu heb ik wat bestanden in de correcte folder gestoken. Ik heb een full upgrade gedaan en de lector toegang gegeven zonder paswoord door zijn key in authorized_keys te stoppen. ook login met wachtwoorden uitgezet met sudo nano /etc/ssh/sshd_config.d/00-hardening.conf PasswordAuthentication no PermitRootLogin prohibit-password. Ook heb ik de timezonectl gechecked deze was al juist. Nu wil ik vanuit bash git commits doen. Dit duurde even omdat ik een personal acces token moest aanmaken voor git clone te doen. Maar na trail en error werkte het.
Nu maak ik een webserver en mosquitto docker container aan terwijl ik de runbook.md aanvul. Ik voeg nu nodered toe aan de compose.yaml file. nu nog denken welke sensors ik wil gebruiken. ook voeg ik influxdb service toe om data op te slagen.

17/12 iot datalab

<<<<<<< HEAD
<<<<<<< HEAD
<<<<<<< HEAD
Eerst controleer ik of alles gecommit is en dat de git status mooi is. Dit was niet het geval dus ik moet git push doen. Ik krijg 403 permission error dus ik genereer een personal token met alle toegang :git personal token 
=======
Eerst controleer ik of alles gecommit is en dat de git status mooi is. Dit was niet het geval dus ik moet git push doen. Ik krijg 403 permission error dus ik genereer een personal token met alle toegang :git personal token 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
>>>>>>> 8bebedb (commit for changes in runbook and readme)
=======
Eerst controleer ik of alles gecommit is en dat de git status mooi is. Dit was niet het geval dus ik moet git push doen. Ik krijg 403 permission error dus ik genereer een personal token met alle toegang :git personal token . Dit werkt nu.
Ik portforward localy om op influxdb te geraken en dat lukt. Nu wil ik met mosquitto een mqtt server runnen en dan sensordata naar nodered verder. Ik sluit de ESP32 aan en upload de code. Ik zou nu op mqtt de berichten zien verschijnen. Ik had hier problemen. In de acl file had ik write en nu readwrite voor toegang te geven en in de code moest ik nog bij client.connect mijn user sensor en wachtwoord meegeven. Ook heb ik ineens de last will erbij gezet. nu krijg ik mqttberichten binnen in de vorm van een json.
>>>>>>> refs/rewritten/main
=======
Eerst controleer ik of alles gecommit is en dat de git status mooi is. Dit was niet het geval dus ik moet git push doen. Ik krijg 403 permission error dus ik genereer een personal token met alle toegang :git personal token 
>>>>>>> 6c1f831 (git commit)
