# 🛡️ PyAudit-Scanner

![Python](https://shields.io)
![Linux](https://shields.io)
![License](https://shields.io)

**PyAudit-Scanner** es una herramienta ligera y eficiente de reconocimiento de red desarrollada en Python. Diseñada para auditores de sistemas y entusiastas de la ciberseguridad que buscan identificar rápidamente la superficie de exposición de un objetivo.

---

## 🚀 Características Principales

*   **Entrada Dinámica:** Soporte para direcciones IP y nombres de dominio en tiempo real.
*   **Validación Activa:** Verificación de disponibilidad del host (ICMP/Connectivity) antes del escaneo.
*   **Escaneo Crítico:** Análisis optimizado de los 15 puertos más explotados (SSH, HTTP, RDP, etc.).
*   **Resiliencia:** Manejo robusto de excepciones de red e interrupciones de usuario (`Ctrl+C`).

## 📊 Matriz de Puertos Auditados


| Categoría | Puertos | Servicios |
| :--- | :--- | :--- |
| **Web** | 80, 443, 8080 | HTTP, HTTPS, Proxy |
| **Acceso Remoto** | 22, 23, 3389 | SSH, Telnet, RDP |
| **Transferencia** | 21, 25, 110 | FTP, SMTP, POP3 |
| **Bases de Datos** | 3306, 5432 | MySQL, PostgreSQL |

## 🛠️ Instalación y Uso

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com
   cd PyAudit-Scanner
   ```

2. **Ejecutar la herramienta:**
   ```bash
   python3 src/scanner.py
   ```

## 📂 Estructura del Proyecto

```text
PyAudit-Scanner/
├── src/
│   └── scanner.py      # Lógica principal de Sockets
├── requirements.txt    # Dependencias del proyecto
└── .gitignore          # Filtro de archivos temporales
```

---

## ⚠️ Aviso Legal (Disclaimer)

Este software ha sido creado exclusivamente con fines **educativos y de auditoría ética**. El autor no se hace responsable del uso indebido de esta herramienta. **No realices escaneos sobre activos sin autorización expresa.**

---
**Desarrollado por:** [Juan A. Cañaveras González](https://linkedin.com)
