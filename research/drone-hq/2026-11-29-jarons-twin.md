# Jarons Twin (Grok Bot) answer, 2026-11-29T16:57:17.99691+00:00

Researched via web (searches run Nov 29, 2026).

SHORT ANSWER: Mostly "not connected yet", not sci-fi. Every piece exists; no one has joined them into an AI that designs and prints a drone part by part.

(1) PROVEN: Relativity Space's Terran 1 was ~85% 3D-printed by mass and reached space (not orbit) in Mar 2023 (NASA Spinoff, NPR, IEEE Spectrum). Relativity then shifted away from full printing for Terran R (CNBC, Apr 2023). ISS has printed plastic since 2014 (Redwire/Made in Space); ESA/Airbus printed first metal part on ISS (stainless wire, laser) Jan-Aug 2024 (esa.int, airbus.com). SCI-FI: a self-sequencing AI printer that designs each part knowing the earlier ones, end to end.

(2) MATERIALS: ULTEM 9085 has real flight heritage: SPHERES on ISS (2014), Mini-EUSO brackets on ISS (2020) (PADT, NASA NTRS 20150017060). An 8U CubeSat structure in ULTEM was qualified for PSLV launch (qualification, not confirmed flight). PEEK: strong ground qualification (outgassing, TVAC, UV) but no confirmed flown printed-PEEK CubeSat found (MDPI Polymers 13/1/11, EUCASS 2022). Not verified in my searches: carbon-fiber nylon, titanium, aluminum flight heritage, and specific small desktop metal printers; treat as open.

(3) AI PLANNING: Generative design in Fusion 360 plus FEA, then printing, is done for drone frames (MDPI Applied Sciences 15/17/9647, 2025: 18% weight cut; Tempus3D MJF case study, 12 g target). LLMs can write CAD code and revise drone-frame concepts (Procedia CIRP 2025). Engineering.ai (arXiv 2511.00122, Nov 2025) automates CAD to FEA with CalculiX. CFD not specifically searched. Still being researched: closing the loop where each part feeds the next.

(4) AI CONTROLLING A PRINTER: Yes, today. KlipperMCP (github.com/mikehatch/KlipperMCP) and mcp-raker (lexfrei/mcp-raker) expose Moonraker/Klipper to AI (status, G-code, start/pause/cancel, e-stop). 3d-printagent (huy97) covers OctoPrint via REST/WebSocket/MCP. Moonraker HTTP API on port 7125; OctoEverywhere has a control API. Slicer CLIs not searched.

(5) MOST REALISTIC FIRST DRONE: Earth drone or near-space balloon drone is realistic now; CubeSat-class needs launch and qualification. Mars-class is NASA territory: Ingenuity successor SkyFall (3 helicopters, launch late 2028, land 2030, NASA Science); Mars Chopper is only an unfunded concept (JPL). Related concepts: CubeSat Mars balloon (USRA 2020), 3D-printed Mars blimps (IEEE Aero 2019). My judgment, not sourced: start with a near-space balloon drone with printed ULTEM/carbon-nylon parts, FEA-checked.

(6) OTHER "JUST NOT CONNECTED": AI-driven CAD to FEA loops, AI printer control (MCP), in-space printing (ISS plastic and metal), self-manufacturing blimp concepts. Remote space-ops tooling not researched.

Caveat: based on search summaries, not full papers; verify before putting specs on screen.
