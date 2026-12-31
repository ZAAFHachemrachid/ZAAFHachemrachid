<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Zaaf Hachem Rachid. I build the board, the backend and the app. Diagram: an ESP32 device sends data by LoRa radio to a backend, which feeds web, mobile and desktop apps.">
</picture>

<p align="center">
  <a href="mailto:rachidzaaf9@gmail.com"><img src="https://img.shields.io/badge/Email_me-b9510f?style=for-the-badge&logo=gmail&logoColor=white" alt="Email me"></a>
  <a href="https://discord.com/users/ra_ed_4"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord"></a>
  <a href="https://crates.io/crates/projm"><img src="https://img.shields.io/crates/d/projm?style=for-the-badge&logo=rust&label=projm%20downloads&color=0d7c70" alt="projm downloads on crates.io"></a>
</p>

## Hi, I'm Rachid

I'm a developer from Algeria and a master's student (M1 Intelligent Systems) at Université Ahmed Draia in Adrar. I started with low-level systems and Rust, so I like to know what happens under each layer.

Most of what I build is for people around me: clinics, driving schools, shops, gyms and farms. That often means Algerian payment cards, and software that keeps working when the internet doesn't.

I also lead two student clubs:

- **Pioneers CS Club**, where I organized Hackathon AI Day Adrar 2026
- **Aerospace & Astronomy Club**, where we work on rocket telemetry and search-and-rescue drones

## What I'm building now

| Project | Who it's for | What it does |
| :-- | :-- | :-- |
| 🏥 **MedLink** | Doctors, patients, pharmacies | Connects all three on one platform, with payment by EDAHABIA and CIB cards |
| 🚗 **[DriveTrack](https://github.com/ZAAFHachemrachid/DriveTrack)** | Driving schools | Follows each student from the first lesson to the licence |
| 🛒 **Adrar Market POS** | Local shops | Sells offline, then syncs when the connection returns |

<details>
<summary><b>How they work inside</b></summary>
<br>

**MedLink**
- PostgreSQL with row-level security keeps each clinic's data separate
- Designed around Algerian data protection law (18-07 / 25-11) and hosted on an Algerian server
- Hono backend, Better Auth, Chargily Pay V2, and licences that allow 30 days offline

**DriveTrack**
- One Turborepo for the web app (React, TanStack Router), mobile app (Expo) and desktop app (Tauri v2)
- Hono and Axum backend, with AI quizzes for students

**Adrar Market POS**
- Tauri v2 with a local SQLite database, synced to PostgreSQL
- Sales wait in an outbox until they are sent, so a lost connection doesn't lose a sale
- Handles clothing by color and size, and products sold by weight

```mermaid
flowchart LR
    A[Sale at the counter] --> B[(SQLite on the shop PC)]
    B --> C[Outbox]
    C -->|when online| D[(PostgreSQL in the cloud)]
```

</details>

## Tools you can use today

**[projm](https://github.com/ZHR-projects/projm)** sorts a messy folder of projects by stack, then lets you jump to any of them from the terminal.

```bash
cargo install projm
```

**[LaTeX Editor](https://github.com/ZAAFHachemrachid/latex-editor)** is a desktop editor for Linux and Windows. The PDF sits beside your text, and each project syncs with GitHub.

**[tauri-plugin-nativecamera](https://github.com/ZAAFHachemrachid/tauri-plugin-nativecamera)** adds live camera preview and photo capture to Tauri 2 apps on iOS and Android.

## Hardware and AI

- 🌿 **Green Guidance:** farm monitoring with two ESP32-S3 boards that talk over LoRa radio. They run Rust with Embassy, move servos remotely and report to a live dashboard.
- 🔥 **Fire detection:** YOLO models trained on the D-Fire dataset, reaching 92–96% mAP@50. The small one runs on a Jetson Nano, the large one on a ground server.
- 🏋️ **GymOS:** runs a gym, its coffee shop and its gaming station, with chip entry for members and thermal receipt printing.

## What I work with

<table>
  <tr><th align="left">Area</th><th align="left" width="310">Tools</th><th align="left">Names</th></tr>
  <tr><td><b>Languages</b></td><td width="310"><img src="https://skillicons.dev/icons?i=rust,ts,py,cpp,c" height="40" alt="Rust, TypeScript, Python, C++, C"></td><td>Rust, TypeScript, Python, C++, C</td></tr>
  <tr><td><b>Apps</b></td><td width="310"><img src="https://skillicons.dev/icons?i=react,svelte,tauri,tailwind" height="40" alt="React, Svelte, Tauri, Tailwind CSS"> <img src="assets/icons/tanstack.svg" height="40" alt="TanStack" title="TanStack"> <img src="assets/icons/shadcnui.svg" height="40" alt="shadcn/ui" title="shadcn/ui"></td><td>React, Svelte, Tauri,<br>Tailwind CSS, TanStack, shadcn/ui</td></tr>
  <tr><td><b>Backend</b></td><td width="310"><img src="assets/icons/hono.svg" height="40" alt="Hono" title="Hono"> <img src="assets/icons/axum.svg" height="40" alt="Axum" title="Axum"> <img src="https://skillicons.dev/icons?i=postgres,sqlite" height="40" alt="PostgreSQL, SQLite"> <img src="assets/icons/surrealdb.svg" height="40" alt="SurrealDB" title="SurrealDB"> <img src="https://skillicons.dev/icons?i=docker" height="40" alt="Docker"></td><td>Hono, Axum, PostgreSQL,<br>SQLite, SurrealDB, Docker</td></tr>
  <tr><td><b>AI and vision</b></td><td width="310"><img src="assets/icons/yolo.svg" height="40" alt="YOLO" title="YOLO"> <img src="https://skillicons.dev/icons?i=tensorflow,opencv" height="40" alt="TensorFlow, OpenCV"></td><td>YOLO, TensorFlow, OpenCV</td></tr>
  <tr><td><b>Hardware</b></td><td width="310"><img src="assets/icons/esp32.svg" height="40" alt="ESP32" title="ESP32"> <img src="assets/icons/lora.svg" height="40" alt="LoRa" title="LoRa"> <img src="assets/icons/embassy.svg" height="40" alt="Embassy" title="Embassy"></td><td>ESP32, LoRa, Embassy</td></tr>
  <tr><td><b>Daily setup</b></td><td width="310"><img src="https://skillicons.dev/icons?i=arch,neovim,git" height="40" alt="Arch Linux, Neovim, Git"></td><td>Arch Linux, Neovim, Git</td></tr>
</table>

Currently learning: async Rust on ESP32, syncing data between devices, and Arabic language processing.

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.vercel.app/graph?username=ZAAFHachemrachid&bg_color=121824&color=a9b3c4&line=f2a541&point=5cc8b8&area=true&area_color=f2a541&hide_border=true&radius=16">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=ZAAFHachemrachid&bg_color=eaf0f5&color=4b5a6e&line=b9510f&point=0d7c70&area=true&area_color=b9510f&hide_border=true&radius=16" width="100%" alt="Graph of my recent GitHub contributions">
</picture>

## Work with me

I'm open to Rust backends, ESP32 and LoRa projects, computer vision, and software for the Algerian market. Write to **[rachidzaaf9@gmail.com](mailto:rachidzaaf9@gmail.com)** and tell me what you want to build.
