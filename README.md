# PyAudit-Scanner 🛡️

**PyAudit-Scanner** es una herramienta ligera de reconocimiento de red desarrollada en Python. Está diseñada para auditores de sistemas y entusiastas de la ciberseguridad que necesitan identificar rápidamente puertos abiertos y servicios activos en un objetivo (IP o dominio).

---

## 🚀 Características
- **Entrada Dinámica:** Permite introducir cualquier IP o dominio en tiempo real.
- **Validación de Objetivos:** Comprueba si el host es alcanzable antes de iniciar el escaneo.
- **Escaneo Optimizado:** Enfocado en los 15 puertos más comunes y críticos (SSH, HTTP, FTP, RDP, etc.).
- **Manejo de Errores:** Control de interrupciones (Ctrl+C) y errores de resolución de red de forma limpia.

---

## 📁 Estructura del Proyecto
- `src/scanner.py`: Script principal con la lógica de conexión por sockets.
- `requirements.txt`: Información sobre dependencias (librerías estándar).
- `.gitignore`: Filtro para evitar la subida de archivos temporales al repositorio.

---

## 🛠️ Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com
   ```

2. **Navegar a la carpeta:**
   ```bash
   cd PyAudit-Scanner
   ```

3. **Ejecutar la herramienta:**
   ```bash
   python src/scanner.py
   ```

---

## 📊 Puertos Auditados
La herramienta verifica servicios clave como:
- **Web:** 80, 443, 8080
- **Administración:** 22 (SSH), 23 (Telnet), 3389 (RDP)
- **Transferencia:** 21 (FTP), 25 (SMTP)
- **Bases de Datos:** 3306 (MySQL), 5432 (PostgreSQL)

---

## ⚠️ Descargo de Responsabilidad (Disclaimer)
Este software ha sido creado exclusivamente con fines **educativos y de auditoría ética**. El autor no se hace responsable del uso indebido de esta herramienta. No realices escaneos sobre activos de los que no tengas autorización explícita por escrito.

---
**Desarrollado por:** [Tu Nombre o Usuario de GitHub]
