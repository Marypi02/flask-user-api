# REST API - Gestione utenti

## Descrizione
Questa REST API, sviluppata in Python con Flask, permette di gestire utenti in un database **SQLite**.
Le principali funzionalità includono:
- Registrazione dell'utente
- Login
- Modifica dati utente
- Eliminazione utente
- Recupero dati utente
- Recupero lista utenti

Il progetto utilizza **Blueprints** per separare la logica dell'autenticazione (**auth_routes.py**) dalla gestione degli utenti (**user_routes.py**).

## Ambiente di esecuzione
Il codice è stato eseguito su una macchina **MAIDE** (basata su Raspberry Pi) con:
- **Sistema operativo**: Debian GNU/Linux 12 (bookworm)
- **Architettura**: ARM64
- **Python**: 3.11
- **Database**: SQLite 3
- **Server Web**: Flask

## Installazione
Il progetto è già presente sulla macchina **MAIDE** nella cartella: 
```
/home/pi/RESTApi
```
E' necessario creare (o attivare) l'ambiente virtuale:
```
python3 -m venv venv
source venv/bin/activate
```

e installare le dipendenze necessarie per eseguire il progetto contenute nel file **requirements.txt** . Per installarle:
```
pip install -r requirements.txt
```

Tra le librerie principali, ci sono:
- **Flask** -> Framework web per creare API REST
- **passlib** -> Gestione hash delle password
- **sqlite3** -> Database locale (integrato in Python)

## Configurazione Database
Il database SQLite è salvato nel file **usersDB.db** . 

Se il programma viene eseguito per la prima volta, il database non esiste. Quindi:
- eseguire il file **database.py**. In questo modo verranno creati il file **usersDB.db** e la tabella **users** .

Per visualizzare le tabelle presenti nel DB eseguire:
```
sqlite3 usersDB.db
.tables
```

## Certificati SSL 
L'applicazione utilizza HTTPS per garantire una comunicazione sicura tra client e server.

A tal fine sono necessari un **certificato** (**cert.pem**) e una **chiave privata** (**key.pem**), il cui percorso deve essere specificato nel codice **app.py**:

```
app.run(ssl_context=(r'/percorso/del/cert.pem',
            r'/percorso/della/key.pem'), debug=True, port=5001)
```

## Creazione certificati autofirmati 
Lavorando in un ambiente di sviluppo, è stato utilizzato il comando **OpenSSL**:
```
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes
```
per generare un certificato autofirmato.

Dopo aver eseguito il comando, vengono richieste alcune informazioni per il certificato, come il nome del paese, il nome dell'organizzazione, ecc.

Terminata l'esecuzione del comando, verranno generati due file, **nome_certificato.pem** e **nome_chiave.pem** .

## Interfaccia Web (HTML & CSS)
Oltre alla REST API, il progetto include anche una semplice interfaccia grafica in **HTML** e **CSS** utilizzata per testare il funzionamento dell'applicazione.

Questa interfaccia non è pensata come frontend definitivo, ma rappresenta un rapido strumento per verificare il corretto funzionamento del backend. I file principali si trovano nelle cartelle:
- **/static** --> Contiene i file CSS
- **/templates** --> Contiene i file HTML

L'interfaccia utilizza anche **JavaScript** per gestire l'interattività lato client. In particolare, è usato per:
- **Validare i dati lato client** prima di inviarli al server (es. eseguendo controlli sul formato dell'email, lunghezza minima della password).
- **Inviare dati al backend** tramite Fetch API senza ricaricare la pagina, attraverso richieste HTTP asincrone (AJAX).
- **Gestire le risposte dal server** per mostrare messaggi di errore o di conformità all'utente.
- **Reindirizamento automatico** verso altre pagine dopo che l'operazione si è conclusa con successo (es. registrazione o login).

## Avvio del server
Una volta creato il certificato e il database:
```
cd /home/pi/RESTApi
source venv/bin/activate
python app.py
```
L'app sarà raggiungibile su:
```
https://<IP_MAIDE>:5001
```

## Endpoints API
| Metodo | Endpoint         | Descrizione                                    |
| ------ |------------------|------------------------------------------------|
| POST   | `/review`        | Reindirizza alla dashboard dell'utente loggato |
| POST   | `/signin`        | Effettua il login                              |
| POST   | `/signup`        | Registra un nuovo utente                       |
| GET    | `/users`         | Restituisce tutti gli utenti                   |
| GET    | `/users/<email>` | Restituisce un utente specifico                |
| PUT    | `/users/<email>` | Aggiorna i dati di un utente                   |
| DELETE | `/users/<email>` | Elimina un utente                              |
