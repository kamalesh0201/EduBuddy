📘 EduBuddy – AI-Powered Multi-Agent Learning Assistant

EduBuddy is an AI-driven multi-agent learning assistant designed to give students personalized, 24/7 academic support. Built with a modular architecture, the system uses specialized AI agents to explain concepts, answer doubts, generate study plans, create quizzes, and track learning progress. One of the core agents is powered by Google Gemini, enabling high-quality explanations and reasoning.

This project showcases how intelligent agents, memory, and tools can work together to deliver personalized education at scale.

🚀 Features

✨ Multi-agent architecture

🤖 Tutor Agent powered by Gemini

❓ Instant doubt solving

📝 Smart study planning based on topics

📊 Quiz generation + performance evaluation

💾 Long-term memory (learning logs, weak areas)

🔧 MCP-style tool for storing learning logs

🧠 Simple orchestrator controlling all agents

📂 Project Structure

agents/ — All AI agents (Tutor, Planner, Doubt Solver, Evaluator, Orchestrator)

memory/ — Long-term memory store

tools/ — MCP store tool for logs

utils/ — Gemini config

main.py — Demo runner

🛠 Tech Stack

Python

Google Gemini (via google-generativeai)

Multi-agent architecture

Lightweight memory system

MCP-style logging tool

▶️ How to Run
pip install -r requirements.txt
python main.py


Add your GEMINI_API_KEY to a .env file before running.

🎯 Purpose

EduBuddy demonstrates how AI agents can make personalized learning accessible, efficient, and engaging—perfect for the Agents for Good track.
