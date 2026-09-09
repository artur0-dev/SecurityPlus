# 🔐 SecurityPlus — Monitorización y Protección de Infraestructura Web

Proyecto de **despliegue, securización y monitorización de un servidor VPS** utilizando herramientas de código abierto. El objetivo es implementar una arquitectura de defensa por capas capaz de **detectar ataques, bloquear amenazas, registrar eventos de seguridad y visualizar la actividad de la infraestructura**.

El proyecto combina un servidor web, controles de seguridad, monitorización y un sistema de copias de seguridad automatizadas.

## 🏗️ Arquitectura

![Arquitectura del proyecto](architecture.png)

La infraestructura está desplegada sobre un **VPS con Ubuntu Server** y utiliza diferentes capas de seguridad:

* 🌐 **Apache + PHP** → Servidor y aplicación web.
* 🗄️ **MySQL** → Base de datos de la aplicación.
* 🛡️ **Suricata IDS** → Detección de actividad y ataques de red.
* 🔥 **ModSecurity WAF** → Protección de la aplicación web.
* 🚫 **Fail2Ban IPS** → Bloqueo automático de direcciones IP maliciosas.
* 📊 **Grafana** → Monitorización y visualización de eventos de seguridad.
* 🐍 **Python + SQLite** → Procesamiento y almacenamiento de alertas.
* 🐚 **Bash + Cron** → Automatización de tareas y backups.
* 🔐 **GPG + MEGA** → Copias de seguridad cifradas y almacenamiento externo.

## 🎯 Objetivos

El proyecto se desarrolló con los siguientes objetivos:

* Securizar un servidor VPS expuesto a Internet.
* Implementar una estrategia de **defensa por capas**.
* Detectar ataques y actividad sospechosa.
* Bloquear automáticamente direcciones IP maliciosas.
* Proteger la aplicación web frente a ataques comunes.
* Centralizar y almacenar eventos de seguridad.
* Monitorizar las direcciones IP que generan actividad sospechosa.
* Automatizar las copias de seguridad.
* Mantener las copias de seguridad cifradas y almacenadas fuera del servidor.

## 🛡️ Capas de seguridad

### 1. Suricata — IDS

**Suricata** se utiliza como sistema de detección de intrusiones de red.

Permite analizar el tráfico y generar alertas ante diferentes tipos de actividad sospechosa, incluyendo:

* Escaneos de puertos.
* SYN Flood.
* HTTP Flood.
* HTTPS Flood.
* SQL Injection.
* Cross-Site Scripting (XSS).
* Actividad relacionada con Nmap.

Las alertas generadas por Suricata se utilizan posteriormente para el análisis y monitorización de la infraestructura.

### 2. ModSecurity — WAF

**ModSecurity** actúa como Web Application Firewall situado delante de la aplicación web.

Se utiliza para detectar y bloquear ataques dirigidos contra la aplicación, incluyendo:

* SQL Injection.
* Cross-Site Scripting.
* Intentos de explotación de vulnerabilidades web.
* Ataques de fuerza bruta.
* Peticiones HTTP maliciosas.

La configuración utiliza las reglas de **OWASP Core Rule Set (CRS)**.

De esta forma, mientras Suricata analiza principalmente el tráfico a nivel de red, ModSecurity proporciona una capa específica de protección para la aplicación web.

### 3. Fail2Ban — Bloqueo automático

**Fail2Ban** analiza diferentes registros del sistema y servicios para detectar comportamientos asociados a ataques.

Cuando se supera el número de intentos configurado, Fail2Ban puede bloquear automáticamente la dirección IP mediante las reglas del firewall.

Se utiliza principalmente para proteger:

* SSH.
* Apache.
* Servicios web.
* Eventos relacionados con ataques detectados.

Esto permite convertir determinadas detecciones en una respuesta automática.

## 📊 Monitorización con Grafana

Una de las partes principales del proyecto es la **monitorización de los eventos de seguridad**.

Los eventos y alertas son procesados y almacenados para poder representarlos mediante **Grafana**.

El dashboard permite analizar información como:

* Direcciones IP de origen.
* Número de ataques detectados.
* Tipos de ataques.
* Actividad sospechosa.
* IPs bloqueadas.
* Evolución temporal de los eventos.

Esto permite tener una visión rápida del estado de seguridad del servidor y analizar qué direcciones IP están generando actividad maliciosa.

### Ejemplo del dashboard

> Añadir aquí una captura del dashboard de Grafana.

```text
┌───────────────────────────────────────────────┐
│              SECURITY DASHBOARD               │
├───────────────────────────────────────────────┤
│                                               │
│  🚨 Alertas       🌐 IPs       🚫 Bloqueadas │
│                                               │
│  ┌─────────────────────────────────────────┐  │
│  │       Ataques detectados por hora       │  │
│  └─────────────────────────────────────────┘  │
│                                               │
│  ┌──────────────────┐ ┌────────────────────┐ │
│  │ Top IPs atacante │ │ Tipo de ataque     │ │
│  └──────────────────┘ └────────────────────┘ │
│                                               │
└───────────────────────────────────────────────┘
```

## 🔐 HTTPS

El servidor web utiliza **HTTPS mediante SSL/TLS**, protegiendo las comunicaciones entre los clientes y la aplicación.

La aplicación utiliza:

```text
Cliente
   │
   │ HTTPS
   ▼
Apache
   │
   ▼
PHP
   │
   ▼
MySQL
```

De esta forma, los datos enviados desde los formularios de la aplicación viajan cifrados durante el transporte.

## 🗄️ Base de datos

La aplicación utiliza **MySQL** como base de datos principal para almacenar la información de usuarios y formularios.

Además, se utiliza **SQLite** para almacenar información relacionada con la seguridad y las alertas procesadas.

Esto permite separar los datos de la aplicación de los datos utilizados para la monitorización de seguridad.

## 💾 Backups automatizados

Se implementó un sistema de copias de seguridad automatizado mediante:

* Bash.
* Cron.
* GPG.
* MEGA.

El proceso se ejecuta automáticamente mediante una tarea programada.

Flujo:

```text
Servidor VPS
     │
     ▼
Backup automático
     │
     ▼
Cifrado GPG
     │
     ▼
Archivo cifrado
     │
     ▼
Almacenamiento externo
     │
     ▼
MEGA
```

El objetivo es disponer de una copia externa y cifrada en caso de pérdida o compromiso del servidor.

## 🔄 Flujo de detección y respuesta

El funcionamiento general de la infraestructura puede resumirse de la siguiente manera:

```text
                 INTERNET
                     │
                     ▼
              ┌─────────────┐
              │   Apache    │
              │    HTTPS    │
              └──────┬──────┘
                     │
             ┌───────▼────────┐
             │   ModSecurity  │
             │      WAF       │
             └───────┬────────┘
                     │
                     ▼
                Aplicación
                     │
                     ▼
                  MySQL

                     ▲
                     │
              ┌──────┴───────┐
              │   Suricata   │
              │     IDS      │
              └──────┬───────┘
                     │
                     ▼
                  Alertas
                     │
             ┌───────┴────────┐
             │                │
             ▼                ▼
          SQLite          Fail2Ban
             │                │
             │                ▼
             │          Bloqueo IP
             │
             ▼
           Grafana
             │
             ▼
       Monitorización
```

## 🧪 Pruebas de seguridad

Para comprobar el funcionamiento de las diferentes capas se realizaron pruebas controladas utilizando herramientas como:

* **Nmap** → Escaneo y reconocimiento.
* Peticiones HTTP/HTTPS maliciosas.
* Pruebas de SQL Injection.
* Pruebas de XSS.
* Intentos de fuerza bruta contra SSH.
* Generación de tráfico anómalo.

El objetivo de estas pruebas fue verificar que los mecanismos de detección y prevención generasen los eventos esperados y que las direcciones IP pudiesen ser bloqueadas cuando correspondiese.

> ⚠️ Todas las pruebas se realizaron sobre infraestructura propia y/o entornos autorizados.

## 🧰 Tecnologías utilizadas

| Categoría                  | Tecnología              |
| -------------------------- | ----------------------- |
| Sistema operativo          | Ubuntu Server           |
| Servidor web               | Apache                  |
| Backend                    | PHP                     |
| Base de datos              | MySQL                   |
| IDS                        | Suricata                |
| WAF                        | ModSecurity + OWASP CRS |
| IPS / protección           | Fail2Ban                |
| Monitorización             | Grafana                 |
| Procesamiento              | Python                  |
| Base de datos de seguridad | SQLite                  |
| Automatización             | Bash + Cron             |
| Cifrado                    | GPG                     |
| Backup externo             | MEGA                    |
| Seguridad web              | HTTPS / SSL/TLS         |
| Reconocimiento             | Nmap                    |

## 📈 Resultados

La implementación permite disponer de una infraestructura con diferentes mecanismos de defensa trabajando conjuntamente:

**Detectar → Analizar → Bloquear → Registrar → Monitorizar → Respaldar**

Esto proporciona una aproximación práctica a un modelo de seguridad basado en **defensa por capas**, combinando controles preventivos, mecanismos de detección y respuesta automatizada.

## 📸 Evidencias

### Suricata

> <img width="1520" height="336" alt="image" src="https://github.com/user-attachments/assets/1022ea71-c571-4161-b49c-7b1e7582c949" />


### ModSecurity

> <img width="819" height="332" alt="image" src="https://github.com/user-attachments/assets/c832f7d3-1ff9-4a5c-9282-15fe5430ed0d" />


### Fail2Ban

> <img width="618" height="362" alt="image" src="https://github.com/user-attachments/assets/9071c5fd-7fb4-4845-af48-290d6c596429" />


### Grafana

> <img width="1534" height="535" alt="image" src="https://github.com/user-attachments/assets/5b3e91da-febe-4fe9-9627-1c63d5610dea" />


### Backups

> <img width="1618" height="124" alt="image" src="https://github.com/user-attachments/assets/cbc39d8b-55ee-4202-ba93-1f561ce361ee" />


## 📂 Estructura del proyecto

```text
├── apache/
├── modsecurity/
├── suricata/
├── fail2ban/
├── grafana/
├── scripts/
│   └── backup.sh
├── database/
├── docs/
└── README.md
```

## 🚀 Principales aprendizajes

Durante el desarrollo del proyecto se trabajó con conceptos relacionados con:

* Administración y securización de servidores Linux.
* Seguridad de redes.
* IDS/IPS.
* Web Application Firewalls.
* Análisis de logs.
* Detección de ataques.
* Automatización de respuestas.
* Monitorización de infraestructura.
* Protección de servicios expuestos a Internet.
* Copias de seguridad y cifrado.
* Administración de Apache, PHP y MySQL.
* Análisis de actividad maliciosa.

Proyecto personal orientado a **Ciberseguridad, SOC, Blue Team y administración segura de infraestructuras**.


