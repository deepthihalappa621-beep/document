# TOUR AI — AI TRIP PLANNER (Main Project Phase-2 Presentation)

## Page 1: Title & Team Details
- **Institution:** Rajeev Institute of Technology (RIT), Hassan
- **Department:** Department of Computer Science & Engineering
- **Presentation:** Main Project Phase-2 Presentation on **"TOUR AI-AI TRIP PLANNER"**
- **Submitted By:**
  - BHAVANI (`4RA23CS012`)
  - DARSHINI P (`4RA23CS024`)
  - DEEPTHI L H (`4RA23CS028`)
  - GOWTHAMIN N Y (`4RA23CS066`)
- **Under the Guidance of:** Ms. KUSUMA, Assistant Professor, Dept. of CSE, RIT, Hassan

<!-- PAGE: 2 -->
## Page 2: Contents
1. Introduction
2. Problem Statement
3. Objectives
4. Literature Survey
5. Proposed System
6. Requirements
7. System Architecture
8. Methodology
9. Implementation
10. Result
11. Advantages
12. Applications
13. Methodology
14. Conclusion
15. Reference

<!-- PAGE: 3 -->
## Page 3: Introduction
Tour AI (AI Trip Planner) is a web-based travel planning system built with **Flask**, **Bootstrap**, and **Leaflet** that helps users discover destinations and organize trips from a single platform. It combines a curated landing showcase, account and Google OAuth authentication, persistent user profiles with trip and gallery history, and an interactive planner flow. Users can browse destinations, search with quick prompts, and manage their saved travel activity seamlessly across sessions, bringing trip discovery, account management, and itinerary planning together in one place.

<!-- PAGE: 4 -->
## Page 4: Problem Statement
- Travelers often struggle to find accurate, up-to-date destination details, stays, transit options, and local guides in one place.
- Travel information is frequently scattered across booking portals, maps, blogs, and separate planning tools.
- Rigid search filters and static lists often fail to capture natural, open-ended trip prompts or mood-based preferences.
- A unified, intuitive platform is needed to deliver fast, relevant itineraries and destination recommendations.
- Users may not know which tools or sources to check for specific trip stages, such as weather, routing, stays, or saved memories.
- Fragmented account sessions and manual tracking can cause lost profile updates, trip history, and uploaded travel photos across visits.

<!-- PAGE: 5 -->
## Page 5: Objectives
- To develop a web-based AI trip planner for discovering destinations, browsing curated stays, and building itineraries end-to-end.
- To understand natural-language and quick-prompt travel queries across regions, budgets, and trip durations.
- To deliver reliable authentication—including credential login/registration, Google sign-in, and clean session logout.
- To maintain persistent user profiles with avatar uploads, live previews, saved trip history, and travel gallery items across visits.
- To provide interactive exploration through a landing showcase, map/globe views, and assistant workflows with responsive layouts.

<!-- PAGE: 6 -->
## Page 6: Literature Survey (Sl. No 01 to 03)
1. **Sl. No 01:** *TravelPlanner: A Benchmark for Real-World Planning with Language Agents* — **Author:** J. Xie et al. (2023) | **Technology:** LLM agents, tool-augmented planning, constraint satisfaction | **Drawbacks:** Struggles with multi-constraint optimization (budget, timing, transit) and often produces infeasible itineraries.
2. **Sl. No 02:** *A Survey on Recommender Systems for Tourism and Travel Planning* — **Author:** J. Bao et al. (2023) | **Technology:** Collaborative filtering, content-based filtering, hybrid ML | **Drawbacks:** Suffers from cold-start problems for new users and relies on static ratings rather than dynamic prompts.
3. **Sl. No 03:** *Personalized Itinerary Recommendation Using Context-Aware Deep Learning* — **Author:** S. Chen et al. (2023) | **Technology:** Deep Learning, NLP, context-aware POI recommendation | **Drawbacks:** Requires large historical user-trip datasets and lacks transparent, editable itinerary controls.

<!-- PAGE: 7 -->
## Page 7: Literature Survey (Sl. No 04 to 06)
4. **Sl. No 04:** *Integrating Large Language Models with Knowledge Graphs for Travel Assistance* — **Author:** R. Patel et al. (2024) | **Technology:** LLM, RAG, Knowledge Graphs, semantic retrieval | **Drawbacks:** High dependency on up-to-date external APIs; outdated data leads to inaccurate stay or route details.
5. **Sl. No 05:** *Interactive Web-Based Spatial Visualization for Smart Tourism* — **Author:** M. K. Gupta et al. (2024) | **Technology:** Web GIS, Leaflet, RESTful APIs, responsive front-end | **Drawbacks:** Limited personalization, weak user profile persistence, and no unified assistant workflow.
6. **Sl. No 06:** *Secure Authentication and Session Management in Cloud Travel Portals* — **Author:** A. Sharma et al. (2025) | **Technology:** OAuth 2.0, session cookies, relational/JSON hybrid storage | **Drawbacks:** Fragmented session handling across social and credential logins.

<!-- PAGE: 8 -->
## Page 8: Proposed System
The proposed system is **Tour AI (AI Trip Planner)**, an AI-powered web-based travel planning platform built with Flask that provides quick, personalized destination discovery and itinerary organization through a single web interface. It understands natural-language and quick-prompt queries to help users explore curated stays, routes, and local guides, retrieving destination details from its curated travel catalog and displaying interactive map views using Leaflet. Designed with a responsive Bootstrap layout for seamless browsing across desktop and mobile devices, the system supports multi-modal user authentication—including credential sign-in/registration and Google OAuth 2.0—alongside persistent user profiles with avatar uploads, live previews, saved trip history, and travel gallery storage.

<!-- PAGE: 9 -->
## Page 9: Hardware Requirements
- **Computer/Laptop:** Used for developing, running, and testing the web-based AI trip planner.
- **Processor:** Intel Core i3 or equivalent processor is sufficient for running the Flask server and web interface.
- **RAM:** Minimum 4 GB RAM is required for smooth execution of Python, Flask, SQLite, and browser-based map rendering.
- **Storage:** At least 10 GB of free storage is recommended for project files, database records, uploaded profile photos/gallery images, and required libraries.
- **Display:** Standard HD monitor or laptop screen (1366×768 or higher) for clear viewing of curated destination cards, Leaflet maps, and dashboards.
- **Internet Connection:** Required for downloading Python packages, loading Bootstrap/Leaflet assets and map tiles, Google OAuth sign-in, and accessing the web application.

<!-- PAGE: 10 -->
## Page 10: Software Requirements
- **Operating System:** Windows 10/11, macOS, or Linux.
- **Programming Language:** Python (3.10 or higher) along with HTML5, CSS3, and JavaScript.
- **Web Framework & Frontend:** Flask (backend), Bootstrap 5 (responsive UI), and Leaflet (interactive map visualization).
- **Database & Storage:** SQLite for user accounts, trip history, and gallery records, alongside local JSON storage for persistent profile details.
- **Code Editor & Terminal:** Visual Studio Code (or equivalent IDE) and PowerShell/Terminal with a Python virtual environment.
- **Web Browser:** Latest version of Google Chrome, Microsoft Edge, or Mozilla Firefox for testing and using the application.

<!-- PAGE: 11 -->
## Page 11: System Architecture
The System Architecture of Tour AI consists of:
- **Travelers / Users** interacting with the **Web Interface** (HTML, CSS, Bootstrap, Leaflet).
- **Backend (Python Flask):**
  1. User Query Input <-> Authentication Service (Login / Google OAuth)
  2. Query Preprocessing & Intent
  3. Destination Search & Matching
  4. Interactive Planning / Retrieval -> branches into Travel Catalog Retrieval (Stays, Routes, Guides), Map Service (Leaflet Visualization), and Itinerary Generation
  5. Result Processing & Formatting
  6. Trip History / Profile & Gallery Sync
- **Data Stores:**
  - **SQLite Database:** Users, Trip History, Gallery Items.
  - **Travel Knowledge Base:** 24+ Curated Stays, Routes, Guides.
  - **Profile Store:** JSON Profiles & Avatars.
- **Output to User:** Itinerary View, Map View, Curated Stays, Trip History, Profile & Gallery.

<!-- PAGE: 12 -->
## Page 12: System Architecture Components (Cont.)
- **User:** Travelers and users browse destinations and enter their trip queries.
- **Web Interface:** Accepts natural-language queries, quick prompts, and map/card selections.
- **Backend:** Flask processes routing, authentication, sessions, and trip-planning requests.
- **NLP Processing:** Preprocesses user prompts and identifies destination preferences, stays, and routes.
- **Semantic Retrieval:** Finds the most relevant destinations, curated stays, and local guides.
- **Knowledge Base:** Contains curated holiday stays, destination details, routes, and guides.
- **Response:** Generates personalized itineraries and interactive Leaflet map views.
- **Database:** Stores user accounts, saved trip history, travel gallery items, and profile data.
- **Admin:** Manages curated destination listings, stay details, and travel catalog updates.
- **Output:** Provides itineraries, interactive maps, curated stays, trip history, and profile/gallery views to the user.

<!-- PAGE: 13 -->
## Page 13: Methodology
- **Query Preprocessing:** Interprets natural-language travel prompts and quick-prompt selections.
- **Preference Extraction:** Identifies destination, budget, duration, and stay requirements.
- **Catalog Matching:** Searches curated stays, routes, and local guides for relevant options.
- **Map Visualization:** Plots destinations and routes using interactive Leaflet maps.
- **Itinerary Generation:** Organizes matched places into clear, structured trip plans.
- **Database & Auth:** Manages logins, Google OAuth, saved trips, and profiles via SQLite and JSON.
- **SQLite Database:** Stores users, chat history, feedback and unanswered queries.

<!-- PAGE: 14 -->
## Page 14: Implementation Modules
- **Authentication Module:** Handles credential login, registration, Google OAuth 2.0, and clean logout.
- **AI Trip Planner Module:** Processes natural-language queries and quick prompts to generate itineraries.
- **Destination Catalog Module:** Displays curated holiday stays, routes, and local guides with overlays.
- **Interactive Map Module:** Uses Leaflet to visualize destinations, stays, and routes on a map.
- **Dashboard Module:** Shows the user's profile summary, saved trip history, and travel gallery.
- **Profile Management Module:** Supports editing details and uploading avatars with live previews.
- **Database & Sync Module:** Uses SQLite for accounts/trips and local JSON for persistent profiles.

<!-- PAGE: 15 -->
## Page 15: Results — Login Page
- **Login Page:** Provides secure access to the assistant/platform for registered users. Users can sign in using their email address and password, or create a new account.

<!-- PAGE: 16 -->
## Page 16: Results — Chatbot Interface
- **Chatbot Interface:** Allows users to ask queries in multiple languages (such as English, Kannada-English, or Hindi-English), provides quick-question buttons, and supports both text and voice-based interaction.

<!-- PAGE: 17 -->
## Page 17: Results — Admin Panel
- **Admin Panel:** Allows administrators to manage and update FAQs and information. It displays overview metrics (393 total queries, 85% average confidence, 16 helpful votes, 2 not helpful, 201 total FAQs, 3 unanswered), queries by category, and a table of unanswered or low-confidence questions for review.

<!-- PAGE: 18 -->
## Page 18: Advantages
- **Strong Security:** Protects user accounts with Google OAuth 2.0, hashed passwords, and environment-backed credentials.
- **Centralized Workspace:** Combines destination discovery, profile management, and saved itineraries in one place.
- **Engaging 3D Interface:** Makes exploring locations and planning trips more visual and intuitive than static lists.
- **Lightweight & Scalable:** Built on Flask and SQLite, keeping setup simple while staying ready for cloud deployment.
- **Future-Ready Design:** Modular structure makes it easy to add AI itinerary generation, live routes, and collaborative features.

<!-- PAGE: 19 -->
## Page 19: Applications
- **Personalized Trip Planning:** Discover destinations, organize itineraries, and save preferences in one secure workspace.
- **3D Destination Exploration:** Visually browse global and regional locations using an interactive 3D globe interface.
- **Smart Tourism Promotion:** Help tourism boards, hotels, and agencies showcase curated attractions interactively.
- **Secure Profile Management:** Protect user travel data with Google OAuth 2.0 and credential-based authentication.
- **AI Travel Assistant Foundation:** Support future live route optimization, budget estimation, and AI chat recommendations.

<!-- PAGE: 20 -->
## Page 20: Conclusion
TOURAI 2050 transforms travel planning by uniting destination discovery, personalized profiles, and interactive 3D globe exploration in a single Flask and SQLite workspace. Strict authentication—requiring account creation, credential sign-in, or Google OAuth 2.0—protects user data and prevents unauthorized access. Environment-backed secrets and hashed passwords establish a dependable security baseline ready for cloud deployment. Customizable profiles, media uploads, and responsive layouts keep the journey coherent from landing page to dashboard. While future iterations can add live route optimization and collaborative sharing, the core architecture is already modular and scalable. Overall, TOURAI 2050 delivers a secure, modern foundation for intelligent travel planning.

<!-- PAGE: 21 -->
## Page 21: References [1]–[5]
- **[1]** K. Peyton, S. Unnikrishnan, and B. Mulligan, "A review of university chatbots for student support FAQs and beyond," *Discover Education*, vol. 4, art. 21, 2025.
- **[2]** W. Muttaqin and M. S. Atallah, "Academic Chatbot for Campus Information Services Using Retrieval-Augmented Generation," *SinkrOn*, vol. 10, no. 3, pp. 1330–1339, Jul. 2026.
- **[3]** "Academic FAQ Chatbot using Retrieval Augmented Generation," *JITTER (Jurnal Ilmiah Teknologi dan Komputer)*, vol. 7, no. 2, Aug. 2026.
- **[4]** "Towards Developing a Multimodal Chat Assistant for University," *arXiv preprint arXiv:2607.01115*, Jul. 2026.
- **[5]** "Hybrid AI Learning Systems in Education: A Review of Retrieval-Augmented Generation," *TIJER*, 2026.

<!-- PAGE: 22 -->
## Page 22: References [6]–[9]
- **[6]** "Academic Insight Chatbot: An AI-Powered Chatbot for Student Project Support Using Retrieval-Augmented Generation," in *Proc. 4th Int. Conf. Applied Artificial Intelligence and Computing (ICAAIC)*, 2025.
- **[7]** S. Shriwardhankar et al., "LLM and Retrieval Augmented Generation-based Student Support System for University Students," *Journal of Information Science and Engineering*, vol. 42, no. 5, pp. 1359–1371, Sep. 2026, doi: 10.6688/JISE.202609.4205.0002.
- **[8]** M. R. Baig et al., "A Retrieval-Augmented Multilingual Chatbot for Intelligent College Information Services," *Journal of Information Technology and Digital World*, vol. 8, no. 4, pp. 323–337, Dec. 2026.
- **[9]** "Retrieval-Augmented Generation (RAG) Chatbots for Education: A Survey of Applications," *Applied Sciences*, vol. 15, no. 8, art. 4234, 2025.

<!-- PAGE: 23 -->
## Page 23: Comprehensive 100-Question Training Bank (Tour AI — AI Trip Planner)
1. **Q: What is the title of the project?** A: "TOUR AI-AI TRIP PLANNER" (Main Project Phase-2 Presentation).
2. **Q: Which college and department is this project from?** A: Department of Computer Science & Engineering, Rajeev Institute of Technology (RIT), Hassan.
3. **Q: Who are the team members and their USNs?** A: Bhavani (4RA23CS012), Darshini P (4RA23CS024), Deepthi L H (4RA23CS028), and Gowthamin N Y (4RA23CS066).
4. **Q: Who is the project guide?** A: Ms. Kusuma, Assistant Professor, Dept. of CSE, RIT, Hassan.
5. **Q: How many sections are in the presentation Contents?** A: 15 sections (Introduction, Problem Statement, Objectives, Literature Survey, Proposed System, Requirements, System Architecture, Methodology, Implementation, Result, Advantages, Applications, Methodology, Conclusion, Reference).
6. **Q: What is Tour AI?** A: A web-based travel planning system built with Flask, Bootstrap, and Leaflet to help users discover destinations and organize trips from a single platform.
7. **Q: Which web framework powers the backend of Tour AI?** A: Python Flask.
8. **Q: Which frontend CSS framework is used?** A: Bootstrap 5 for responsive desktop and mobile layouts.
9. **Q: Which library is used for interactive maps?** A: Leaflet.
10. **Q: What authentication methods does Tour AI support?** A: Credential login/registration (email and password) and Google OAuth 2.0.
11. **Q: What database is used in Tour AI?** A: SQLite for user accounts, trip history, and gallery records, plus local JSON for persistent profile details.
12. **Q: What problem do travelers face according to the Problem Statement?** A: Travel information is scattered across booking portals, maps, blogs, and separate planning tools, making it hard to find accurate stays, transit, and local guides in one place.
13. **Q: Why do rigid search filters fail travelers?** A: Static lists and rigid filters cannot capture natural, open-ended trip prompts or mood-based preferences.
14. **Q: What happens with fragmented account sessions?** A: Manual tracking and fragmented sessions cause lost profile updates, trip history, and uploaded travel photos across visits.
15. **Q: What is the primary objective of Tour AI?** A: To develop a web-based AI trip planner for discovering destinations, browsing curated stays, and building itineraries end-to-end.
16. **Q: What types of travel queries does Tour AI understand?** A: Natural-language and quick-prompt travel queries across regions, budgets, and trip durations.
17. **Q: What profile features are included?** A: Persistent user profiles with avatar uploads, live previews, saved trip history, and travel gallery items.
18. **Q: Who authored Literature Survey paper 01 (TravelPlanner)?** A: J. Xie et al. (2023), using LLM agents, tool-augmented planning, and constraint satisfaction; drawback: struggles with multi-constraint optimization.
19. **Q: Who authored Literature Survey paper 02 (Survey on Recommender Systems)?** A: J. Bao et al. (2023), using collaborative/content-based filtering and hybrid ML; drawback: cold-start problem and static ratings.
20. **Q: Who authored Literature Survey paper 03 (Context-Aware Deep Learning)?** A: S. Chen et al. (2023), using Deep Learning and NLP; drawback: requires large historical datasets and lacks editable controls.
21. **Q: Who authored Literature Survey paper 04 (LLMs with Knowledge Graphs)?** A: R. Patel et al. (2024), using LLM, RAG, and Knowledge Graphs; drawback: high dependency on external APIs.
22. **Q: Who authored Literature Survey paper 05 (Spatial Visualization)?** A: M. K. Gupta et al. (2024), using Web GIS, Leaflet, and RESTful APIs; drawback: limited personalization and weak profile persistence.
23. **Q: Who authored Literature Survey paper 06 (Secure Authentication)?** A: A. Sharma et al. (2025), using OAuth 2.0 and session cookies; drawback: fragmented session handling.
24. **Q: What is the minimum processor required?** A: Intel Core i3 or equivalent processor.
25. **Q: What is the minimum RAM required?** A: Minimum 4 GB RAM for Python, Flask, SQLite, and browser map rendering.
26. **Q: How much free storage is recommended?** A: At least 10 GB of free storage.
27. **Q: What display resolution is recommended?** A: Standard HD monitor or laptop screen (1366×768 or higher).
28. **Q: Why is an internet connection required?** A: For downloading Python packages, loading Bootstrap/Leaflet assets and map tiles, Google OAuth sign-in, and accessing the web app.
29. **Q: Which operating systems are supported?** A: Windows 10/11, macOS, or Linux.
30. **Q: Which Python version is required?** A: Python 3.10 or higher, along with HTML5, CSS3, and JavaScript.
31. **Q: Which browsers are supported?** A: Latest versions of Google Chrome, Microsoft Edge, or Mozilla Firefox.
32. **Q: What IDE and terminal are recommended?** A: Visual Studio Code and PowerShell/Terminal with a Python virtual environment.
33. **Q: How many curated stays, routes, and guides are in the Travel Knowledge Base?** A: 24+ curated stays, routes, and guides.
34. **Q: What are the three branches of Interactive Planning / Retrieval in the architecture?** A: Travel Catalog Retrieval (Stays, Routes, Guides), Map Service (Leaflet Visualization), and Itinerary Generation.
35. **Q: What are the five outputs to the user in System Architecture?** A: Itinerary View, Map View, Curated Stays, Trip History, and Profile & Gallery.
36. **Q: What does the NLP Processing component do?** A: Preprocesses user prompts and identifies destination preferences, stays, and routes.
37. **Q: What does the Semantic Retrieval component do?** A: Finds the most relevant destinations, curated stays, and local guides.
38. **Q: What is the role of the Admin in the architecture?** A: Manages curated destination listings, stay details, and travel catalog updates.
39. **Q: What are the 7 steps in the Methodology?** A: Query Preprocessing, Preference Extraction, Catalog Matching, Map Visualization, Itinerary Generation, Database & Auth, and SQLite Database logging.
40. **Q: What does Preference Extraction identify?** A: Destination, budget, duration, and stay requirements.
41. **Q: What does the SQLite Database store according to Methodology?** A: Users, chat history, feedback, and unanswered queries.
42. **Q: How many implementation modules are listed?** A: 7 modules: Authentication, AI Trip Planner, Destination Catalog, Interactive Map, Dashboard, Profile Management, and Database & Sync.
43. **Q: What does the Authentication Module handle?** A: Credential login, registration, Google OAuth 2.0, and clean logout.
44. **Q: What does the Destination Catalog Module display?** A: Curated holiday stays, routes, and local guides with overlays.
45. **Q: What does the Profile Management Module support?** A: Editing user details and uploading avatars with live previews.
46. **Q: What is shown on the Results Login Page?** A: Secure email/password sign-in and an option for new users to create an account.
47. **Q: What features are shown in the Results Chatbot Interface?** A: Multilingual queries (English, Kannada-English, Hindi-English), quick-question chips, and text/voice interaction.
48. **Q: What metrics are shown on the Results Admin Panel?** A: 393 total queries, 85% average confidence, 16 helpful votes, 2 not helpful, 201 total FAQs, and 3 unanswered/low-confidence questions.
49. **Q: What are the 5 key Advantages of Tour AI?** A: Strong Security, Centralized Workspace, Engaging 3D Interface, Lightweight & Scalable (Flask + SQLite), and Future-Ready Modular Design.
50. **Q: How is security enforced in Tour AI?** A: Google OAuth 2.0, hashed passwords, and environment-backed credentials/secrets.
51. **Q: What are the 5 Applications of Tour AI?** A: Personalized Trip Planning, 3D Destination Exploration, Smart Tourism Promotion, Secure Profile Management, and AI Travel Assistant Foundation.
52. **Q: What name is used for the platform in the Conclusion?** A: TOURAI 2050.
53. **Q: What future enhancements are mentioned in the Conclusion?** A: Live route optimization and collaborative itinerary sharing.
54. **Q: How many references are cited in total?** A: 9 references ([1] through [9], spanning 2025–2026).
55. **Q: Who wrote Reference [1]?** A: K. Peyton, S. Unnikrishnan, and B. Mulligan (2025) in *Discover Education*.
56. **Q: Who wrote Reference [2]?** A: W. Muttaqin and M. S. Atallah (Jul. 2026) in *SinkrOn*.
57. **Q: What is the arXiv ID of Reference [4]?** A: `arXiv:2607.01115` ("Towards Developing a Multimodal Chat Assistant for University", Jul. 2026).
58. **Q: What is Reference [7] about?** A: S. Shriwardhankar et al. (Sep. 2026), "LLM and Retrieval Augmented Generation-based Student Support System for University Students" (*JISE*).
59. **Q: What is Reference [8] about?** A: M. R. Baig et al. (Dec. 2026), "A Retrieval-Augmented Multilingual Chatbot for Intelligent College Information Services".
60. **Q: What is Reference [9] about?** A: "Retrieval-Augmented Generation (RAG) Chatbots for Education: A Survey of Applications" (*Applied Sciences*, 2025).
61. **Q: Does Tour AI support mobile devices?** A: Yes, via a responsive Bootstrap 5 layout.
62. **Q: Where are profile avatars stored?** A: In the Profile Store (JSON Profiles & Avatars).
63. **Q: What happens during Query Preprocessing?** A: Natural-language travel prompts and quick-prompt selections are interpreted into structured intent.
64. **Q: What does Catalog Matching do?** A: Searches curated stays, routes, and local guides for relevant options.
65. **Q: How does Map Visualization work?** A: Plots destinations, stays, and routes on interactive Leaflet maps.
66. **Q: What is the benefit of using Flask and SQLite?** A: Lightweight, simple setup while remaining scalable and ready for cloud deployment.
67. **Q: How does Tour AI help tourism boards and hotels?** A: By showcasing curated attractions interactively for Smart Tourism Promotion.
68. **Q: What is the USN of Deepthi L H?** A: `4RA23CS028`.
69. **Q: What is the USN of Bhavani?** A: `4RA23CS012`.
70. **Q: What is the USN of Darshini P?** A: `4RA23CS024`.
71. **Q: What is the USN of Gowthamin N Y?** A: `4RA23CS066`.
72. **Q: What is the role of the Dashboard Module?** A: Displays the user's profile summary, saved trip history, and travel gallery.
73. **Q: What is the role of the AI Trip Planner Module?** A: Processes natural-language queries and quick prompts to generate structured itineraries.
74. **Q: Why is Tour AI better than static travel lists?** A: It provides an engaging 3D interface, interactive maps, and personalized prompt-driven itineraries.
75. **Q: What does the Admin Panel track besides total queries?** A: Category-wise query counts, helpful/not helpful feedback votes, and unanswered/low-confidence questions.
76. **Q: How many total FAQs are shown in the Admin Panel overview?** A: 201 total FAQs.
77. **Q: How many unanswered queries are shown in the Admin Panel overview?** A: 3 unanswered queries.
78. **Q: What is the average confidence shown in the Admin Panel?** A: 85% average confidence.
79. **Q: Which languages are supported in the Chatbot Interface screenshot?** A: English, Kannada-English, and Hindi-English.
80. **Q: What are the quick question categories shown on the Chatbot Interface?** A: Admissions, Faculty & HOD, Transport, Hostel, Placements, Scholarships, Timetable, and Attendance.
81. **Q: What is the Travel Knowledge Base size in the System Architecture?** A: 24+ curated stays, routes, and guides.
82. **Q: What does the Database & Sync Module use?** A: SQLite for accounts/trips and local JSON for persistent profiles.
83. **Q: What does the Interactive Map Module use?** A: Leaflet to visualize destinations, stays, and routes on a map.
84. **Q: What kind of authentication protects user travel data?** A: Google OAuth 2.0 and credential-based authentication with hashed passwords.
85. **Q: Why does Tour AI use environment-backed credentials?** A: To establish a dependable security baseline ready for cloud deployment.
86. **Q: What does Reference [3] cover?** A: "Academic FAQ Chatbot using Retrieval Augmented Generation" (*JITTER*, vol. 7, no. 2, Aug. 2026).
87. **Q: What does Reference [5] cover?** A: "Hybrid AI Learning Systems in Education: A Review of Retrieval-Augmented Generation" (*TIJER*, 2026).
88. **Q: What does Reference [6] cover?** A: "Academic Insight Chatbot: An AI-Powered Chatbot for Student Project Support Using Retrieval-Augmented Generation" (*ICAAIC*, 2025).
89. **Q: What is the drawback of J. Xie et al. (2023)?** A: Struggles with multi-constraint optimization (budget, timing, transit) and often produces infeasible itineraries.
90. **Q: What is the drawback of J. Bao et al. (2023)?** A: Suffers from cold-start problems for new users and relies on static ratings rather than dynamic prompts.
91. **Q: What is the drawback of S. Chen et al. (2023)?** A: Requires large historical user-trip datasets and lacks transparent, editable itinerary controls.
92. **Q: What is the drawback of R. Patel et al. (2024)?** A: High dependency on up-to-date external APIs; outdated data leads to inaccurate stay or route details.
93. **Q: What is the drawback of M. K. Gupta et al. (2024)?** A: Limited personalization, weak user profile persistence, and no unified assistant workflow.
94. **Q: What is the drawback of A. Sharma et al. (2025)?** A: Fragmented session handling across social and credential logins.
95. **Q: Which technologies are used in the Web Interface?** A: HTML5, CSS3, JavaScript, Bootstrap 5, and Leaflet.
96. **Q: What does Itinerary Generation do in Methodology?** A: Organizes matched places into clear, structured trip plans.
97. **Q: What is the purpose of the landing showcase?** A: To provide interactive exploration and curated destination discovery from the first visit.
98. **Q: Can users upload profile photos and travel gallery images?** A: Yes, users can upload avatars with live previews and save travel gallery items across visits.
99. **Q: Is Tour AI modular and scalable?** A: Yes, its modular Flask + SQLite architecture makes it easy to add AI itinerary generation, live routes, and collaborative sharing.
100. **Q: What is the final takeaway of the Tour AI presentation?** A: TOURAI 2050 delivers a secure, modern, lightweight foundation for intelligent travel planning in a single workspace.
