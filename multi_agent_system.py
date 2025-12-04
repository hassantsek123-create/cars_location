#!/usr/bin/env python3
"""
Multi-Agent AI Automation Demo: Content Research Assistant

This demo showcases a practical multi-agent system where different AI agents
collaborate to research a topic, analyze findings, and generate a comprehensive report.

Agents:
1. Coordinator Agent - Orchestrates the workflow and delegates tasks
2. Research Agent - Gathers information and simulates data collection
3. Analyst Agent - Analyzes research findings and extracts insights
4. Writer Agent - Compiles the final report from analyzed data

Architecture:
- Each agent has a specific role and responsibility
- Agents communicate through a message-passing system
- The Coordinator delegates tasks and aggregates results
- Demonstrates task delegation, parallel processing, and result synthesis
"""

import time
import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import random


# ============================================================================
# Message System for Agent Communication
# ============================================================================

class MessageType(Enum):
    """Types of messages that can be passed between agents"""
    TASK_REQUEST = "task_request"
    TASK_RESPONSE = "task_response"
    STATUS_UPDATE = "status_update"
    ERROR = "error"


@dataclass
class Message:
    """
    Message structure for inter-agent communication

    Attributes:
        sender: ID of the agent sending the message
        receiver: ID of the agent receiving the message
        msg_type: Type of message being sent
        content: The actual message payload
        timestamp: When the message was created
    """
    sender: str
    receiver: str
    msg_type: MessageType
    content: Dict[str, Any]
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary format"""
        return {
            "sender": self.sender,
            "receiver": self.receiver,
            "type": self.msg_type.value,
            "content": self.content,
            "timestamp": self.timestamp
        }


# ============================================================================
# Base Agent Class
# ============================================================================

class BaseAgent:
    """
    Base class for all agents in the system

    Provides common functionality like logging, message handling,
    and status tracking that all agents inherit.
    """

    def __init__(self, agent_id: str, name: str, role: str):
        """
        Initialize a base agent

        Args:
            agent_id: Unique identifier for the agent
            name: Human-readable name
            role: Description of the agent's role
        """
        self.agent_id = agent_id
        self.name = name
        self.role = role
        self.status = "idle"
        self.messages: List[Message] = []
        self.results: Dict[str, Any] = {}

    def log(self, message: str, level: str = "INFO"):
        """
        Log agent activities with timestamp

        Args:
            message: The log message
            level: Log level (INFO, WARNING, ERROR)
        """
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] [{level}] {self.name}: {message}")

    def receive_message(self, message: Message):
        """
        Receive a message from another agent

        Args:
            message: The message to receive
        """
        self.messages.append(message)
        self.log(f"Received {message.msg_type.value} from {message.sender}")

    def send_message(self, receiver: str, msg_type: MessageType,
                     content: Dict[str, Any]) -> Message:
        """
        Send a message to another agent

        Args:
            receiver: ID of the receiving agent
            msg_type: Type of message
            content: Message payload

        Returns:
            The created message
        """
        message = Message(
            sender=self.agent_id,
            receiver=receiver,
            msg_type=msg_type,
            content=content
        )
        self.log(f"Sending {msg_type.value} to {receiver}")
        return message

    def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a task - to be implemented by subclasses

        Args:
            task: The task to process

        Returns:
            Task results
        """
        raise NotImplementedError("Subclasses must implement process_task()")


# ============================================================================
# Coordinator Agent
# ============================================================================

class CoordinatorAgent(BaseAgent):
    """
    Coordinator Agent - Orchestrates the entire workflow

    Responsibilities:
    - Break down complex tasks into subtasks
    - Delegate subtasks to specialized agents
    - Aggregate results from all agents
    - Manage workflow execution
    """

    def __init__(self):
        super().__init__(
            agent_id="coordinator",
            name="Coordinator Agent",
            role="Workflow orchestration and task delegation"
        )
        self.agents: Dict[str, BaseAgent] = {}

    def register_agent(self, agent: BaseAgent):
        """
        Register an agent with the coordinator

        Args:
            agent: The agent to register
        """
        self.agents[agent.agent_id] = agent
        self.log(f"Registered agent: {agent.name}")

    def coordinate_research(self, topic: str) -> Dict[str, Any]:
        """
        Coordinate a research task across multiple agents

        Args:
            topic: The research topic

        Returns:
            Aggregated results from all agents
        """
        self.log(f"Starting research coordination for topic: '{topic}'")
        self.status = "coordinating"

        # Phase 1: Research
        self.log("Phase 1: Delegating research tasks")
        research_msg = self.send_message(
            receiver="researcher",
            msg_type=MessageType.TASK_REQUEST,
            content={"task": "research", "topic": topic, "depth": "comprehensive"}
        )

        # Simulate sending message and getting response
        research_agent = self.agents.get("researcher")
        if research_agent:
            research_agent.receive_message(research_msg)
            research_results = research_agent.process_task(research_msg.content)
        else:
            research_results = {"error": "Research agent not found"}

        # Phase 2: Analysis
        self.log("Phase 2: Delegating analysis tasks")
        analysis_msg = self.send_message(
            receiver="analyst",
            msg_type=MessageType.TASK_REQUEST,
            content={
                "task": "analyze",
                "research_data": research_results,
                "focus": "key_insights"
            }
        )

        analyst_agent = self.agents.get("analyst")
        if analyst_agent:
            analyst_agent.receive_message(analysis_msg)
            analysis_results = analyst_agent.process_task(analysis_msg.content)
        else:
            analysis_results = {"error": "Analyst agent not found"}

        # Phase 3: Report Writing
        self.log("Phase 3: Delegating report writing")
        writing_msg = self.send_message(
            receiver="writer",
            msg_type=MessageType.TASK_REQUEST,
            content={
                "task": "write_report",
                "research": research_results,
                "analysis": analysis_results,
                "topic": topic
            }
        )

        writer_agent = self.agents.get("writer")
        if writer_agent:
            writer_agent.receive_message(writing_msg)
            final_report = writer_agent.process_task(writing_msg.content)
        else:
            final_report = {"error": "Writer agent not found"}

        # Aggregate all results
        self.log("Aggregating results from all agents")
        aggregated_results = {
            "topic": topic,
            "research_findings": research_results,
            "analysis": analysis_results,
            "final_report": final_report,
            "coordination_time": datetime.now().isoformat(),
            "status": "completed"
        }

        self.status = "idle"
        self.log("Research coordination completed successfully")

        return aggregated_results


# ============================================================================
# Research Agent
# ============================================================================

class ResearchAgent(BaseAgent):
    """
    Research Agent - Gathers information on topics

    Responsibilities:
    - Simulate data collection from various sources
    - Gather facts, statistics, and references
    - Structure research findings
    """

    def __init__(self):
        super().__init__(
            agent_id="researcher",
            name="Research Agent",
            role="Information gathering and data collection"
        )

        # Simulated knowledge base for demo purposes
        self.knowledge_base = {
            "artificial intelligence": {
                "facts": [
                    "AI is transforming industries through automation and intelligent decision-making",
                    "Machine learning is a subset of AI focused on learning from data",
                    "Deep learning uses neural networks with multiple layers",
                    "AI applications include NLP, computer vision, and robotics"
                ],
                "statistics": [
                    "AI market expected to reach $190 billion by 2025",
                    "70% of companies are exploring AI adoption",
                    "AI can improve productivity by up to 40%"
                ],
                "sources": [
                    "IEEE AI Research Papers 2024",
                    "McKinsey AI Report",
                    "Stanford AI Index"
                ]
            },
            "climate change": {
                "facts": [
                    "Global temperatures have risen by 1.1°C since pre-industrial times",
                    "Renewable energy adoption is accelerating worldwide",
                    "Carbon emissions must be reduced by 45% by 2030",
                    "Climate change affects weather patterns, ecosystems, and economies"
                ],
                "statistics": [
                    "CO2 levels reached 420 ppm in 2024",
                    "Renewable energy grew by 30% in the last 5 years",
                    "Climate-related disasters cost $150B annually"
                ],
                "sources": [
                    "IPCC Climate Reports",
                    "NASA Climate Data",
                    "UN Environmental Programme"
                ]
            },
            "default": {
                "facts": [
                    "This is a multi-agent system demonstration",
                    "Agents collaborate to complete complex tasks",
                    "Each agent has specialized capabilities"
                ],
                "statistics": [
                    "3 specialized agents working together",
                    "Task completion time: varies by complexity"
                ],
                "sources": [
                    "Multi-Agent Systems Research",
                    "AI Coordination Studies"
                ]
            }
        }

    def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process research task by gathering information

        Args:
            task: Task containing topic and research parameters

        Returns:
            Research findings
        """
        self.status = "researching"
        topic = task.get("topic", "").lower()
        depth = task.get("depth", "basic")

        self.log(f"Starting {depth} research on: '{topic}'")

        # Simulate research time
        time.sleep(1)

        # Find relevant knowledge
        knowledge = self.knowledge_base.get(topic, self.knowledge_base["default"])

        # Gather findings
        findings = {
            "topic": topic,
            "research_depth": depth,
            "facts_found": len(knowledge["facts"]),
            "facts": knowledge["facts"],
            "statistics": knowledge["statistics"],
            "sources": knowledge["sources"],
            "confidence": random.uniform(0.8, 0.95),
            "timestamp": datetime.now().isoformat()
        }

        self.log(f"Research completed: Found {len(knowledge['facts'])} facts")
        self.status = "idle"
        self.results = findings

        return findings


# ============================================================================
# Analyst Agent
# ============================================================================

class AnalystAgent(BaseAgent):
    """
    Analyst Agent - Analyzes research findings and extracts insights

    Responsibilities:
    - Process raw research data
    - Identify key patterns and trends
    - Extract actionable insights
    - Assess data quality and relevance
    """

    def __init__(self):
        super().__init__(
            agent_id="analyst",
            name="Analyst Agent",
            role="Data analysis and insight extraction"
        )

    def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process analysis task by examining research data

        Args:
            task: Task containing research data to analyze

        Returns:
            Analysis results with insights
        """
        self.status = "analyzing"
        research_data = task.get("research_data", {})
        focus = task.get("focus", "general")

        self.log(f"Starting analysis with focus on: {focus}")

        # Simulate analysis time
        time.sleep(0.8)

        # Extract data for analysis
        facts = research_data.get("facts", [])
        statistics = research_data.get("statistics", [])
        confidence = research_data.get("confidence", 0.0)

        # Perform analysis
        insights = []

        if len(facts) > 0:
            insights.append({
                "type": "coverage",
                "finding": f"Comprehensive coverage with {len(facts)} key facts identified",
                "importance": "high"
            })

        if len(statistics) > 0:
            insights.append({
                "type": "data_quality",
                "finding": f"Quantitative support provided by {len(statistics)} statistics",
                "importance": "high"
            })

        if confidence > 0.85:
            insights.append({
                "type": "confidence",
                "finding": f"High confidence level ({confidence:.2%}) in research findings",
                "importance": "medium"
            })

        # Generate recommendations
        recommendations = [
            "Focus on the most impactful findings in the final report",
            "Cross-reference statistics with multiple sources",
            "Highlight emerging trends and patterns"
        ]

        if len(facts) < 3:
            recommendations.append("Consider gathering additional research data")

        analysis_results = {
            "focus_area": focus,
            "insights": insights,
            "recommendations": recommendations,
            "data_quality_score": confidence * 100,
            "key_themes": self._extract_themes(facts),
            "summary": f"Analysis complete: {len(insights)} insights generated",
            "timestamp": datetime.now().isoformat()
        }

        self.log(f"Analysis completed: Generated {len(insights)} insights")
        self.status = "idle"
        self.results = analysis_results

        return analysis_results

    def _extract_themes(self, facts: List[str]) -> List[str]:
        """
        Extract key themes from facts (simplified demonstration)

        Args:
            facts: List of fact strings

        Returns:
            List of identified themes
        """
        # In a real system, this would use NLP to extract themes
        # For demo, we'll use simple keyword matching
        themes = []

        keywords = {
            "technology": ["AI", "machine learning", "automation", "digital"],
            "business": ["market", "companies", "productivity", "adoption"],
            "environment": ["climate", "emissions", "renewable", "sustainability"],
            "social": ["people", "society", "impact", "workforce"]
        }

        for theme, words in keywords.items():
            if any(word.lower() in " ".join(facts).lower() for word in words):
                themes.append(theme)

        return themes if themes else ["general"]


# ============================================================================
# Writer Agent
# ============================================================================

class WriterAgent(BaseAgent):
    """
    Writer Agent - Compiles final reports from analyzed data

    Responsibilities:
    - Synthesize information from multiple sources
    - Structure content logically
    - Generate comprehensive reports
    - Ensure clarity and coherence
    """

    def __init__(self):
        super().__init__(
            agent_id="writer",
            name="Writer Agent",
            role="Report compilation and content generation"
        )

    def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process writing task by compiling a comprehensive report

        Args:
            task: Task containing research and analysis data

        Returns:
            Compiled report
        """
        self.status = "writing"
        topic = task.get("topic", "Unknown Topic")
        research = task.get("research", {})
        analysis = task.get("analysis", {})

        self.log(f"Starting report compilation for: '{topic}'")

        # Simulate writing time
        time.sleep(1)

        # Compile report sections
        report = {
            "title": f"Comprehensive Report: {topic.title()}",
            "executive_summary": self._create_executive_summary(research, analysis),
            "key_findings": self._format_findings(research),
            "analysis_insights": self._format_insights(analysis),
            "recommendations": analysis.get("recommendations", []),
            "data_sources": research.get("sources", []),
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "data_quality_score": analysis.get("data_quality_score", 0),
                "themes": analysis.get("key_themes", [])
            }
        }

        # Create full text version
        report["full_text"] = self._generate_full_text(report)

        self.log("Report compilation completed")
        self.status = "idle"
        self.results = report

        return report

    def _create_executive_summary(self, research: Dict, analysis: Dict) -> str:
        """Create an executive summary from research and analysis"""
        facts_count = research.get("facts_found", 0)
        insights_count = len(analysis.get("insights", []))
        quality = analysis.get("data_quality_score", 0)

        summary = (
            f"This report synthesizes research findings from {facts_count} key facts "
            f"and {insights_count} analytical insights. "
            f"The data quality score is {quality:.1f}/100, indicating "
            f"{'high' if quality > 80 else 'moderate'} reliability. "
            f"Key themes include: {', '.join(analysis.get('key_themes', ['general']))}."
        )

        return summary

    def _format_findings(self, research: Dict) -> List[Dict[str, str]]:
        """Format research findings into structured list"""
        findings = []

        for i, fact in enumerate(research.get("facts", []), 1):
            findings.append({
                "number": i,
                "finding": fact,
                "type": "fact"
            })

        for i, stat in enumerate(research.get("statistics", []), len(findings) + 1):
            findings.append({
                "number": i,
                "finding": stat,
                "type": "statistic"
            })

        return findings

    def _format_insights(self, analysis: Dict) -> List[Dict[str, str]]:
        """Format analysis insights into structured list"""
        return analysis.get("insights", [])

    def _generate_full_text(self, report: Dict) -> str:
        """Generate a full text version of the report"""
        sections = []

        # Title
        sections.append("=" * 70)
        sections.append(report["title"].center(70))
        sections.append("=" * 70)
        sections.append("")

        # Executive Summary
        sections.append("EXECUTIVE SUMMARY")
        sections.append("-" * 70)
        sections.append(report["executive_summary"])
        sections.append("")

        # Key Findings
        sections.append("KEY FINDINGS")
        sections.append("-" * 70)
        for finding in report["key_findings"]:
            sections.append(f"{finding['number']}. [{finding['type'].upper()}] {finding['finding']}")
        sections.append("")

        # Analysis Insights
        sections.append("ANALYSIS INSIGHTS")
        sections.append("-" * 70)
        for insight in report["analysis_insights"]:
            sections.append(f"• {insight['finding']} (Importance: {insight['importance']})")
        sections.append("")

        # Recommendations
        sections.append("RECOMMENDATIONS")
        sections.append("-" * 70)
        for i, rec in enumerate(report["recommendations"], 1):
            sections.append(f"{i}. {rec}")
        sections.append("")

        # Metadata
        sections.append("REPORT METADATA")
        sections.append("-" * 70)
        metadata = report["metadata"]
        sections.append(f"Generated: {metadata['generated_at']}")
        sections.append(f"Data Quality: {metadata['data_quality_score']:.1f}/100")
        sections.append(f"Themes: {', '.join(metadata['themes'])}")
        sections.append("")

        return "\n".join(sections)


# ============================================================================
# Multi-Agent System Manager
# ============================================================================

class MultiAgentSystem:
    """
    Main system that initializes and manages all agents

    This class demonstrates:
    - Agent initialization and registration
    - System-wide coordination
    - Result presentation
    """

    def __init__(self):
        """Initialize the multi-agent system"""
        print("\n" + "=" * 70)
        print("MULTI-AGENT AI AUTOMATION SYSTEM".center(70))
        print("=" * 70)
        print("\nInitializing agents...\n")

        # Create coordinator
        self.coordinator = CoordinatorAgent()

        # Create specialized agents
        self.researcher = ResearchAgent()
        self.analyst = AnalystAgent()
        self.writer = WriterAgent()

        # Register agents with coordinator
        self.coordinator.register_agent(self.researcher)
        self.coordinator.register_agent(self.analyst)
        self.coordinator.register_agent(self.writer)

        print("\n✓ All agents initialized and registered")
        print("=" * 70)

    def run_research_task(self, topic: str) -> Dict[str, Any]:
        """
        Execute a research task using the multi-agent system

        Args:
            topic: The research topic

        Returns:
            Complete results from all agents
        """
        print(f"\n\nStarting research task for topic: '{topic}'")
        print("=" * 70)
        print()

        # Execute coordinated research
        results = self.coordinator.coordinate_research(topic)

        return results

    def display_results(self, results: Dict[str, Any]):
        """
        Display the final results in a formatted manner

        Args:
            results: The aggregated results from all agents
        """
        print("\n\n" + "=" * 70)
        print("FINAL RESULTS".center(70))
        print("=" * 70)

        # Display final report
        report = results.get("final_report", {})
        if "full_text" in report:
            print("\n" + report["full_text"])

        print("\n" + "=" * 70)
        print("SYSTEM STATISTICS".center(70))
        print("=" * 70)

        # Display statistics
        research = results.get("research_findings", {})
        analysis = results.get("analysis", {})

        print(f"\nResearch Agent:")
        print(f"  - Facts gathered: {research.get('facts_found', 0)}")
        print(f"  - Statistics found: {len(research.get('statistics', []))}")
        print(f"  - Confidence: {research.get('confidence', 0):.1%}")

        print(f"\nAnalyst Agent:")
        print(f"  - Insights generated: {len(analysis.get('insights', []))}")
        print(f"  - Data quality score: {analysis.get('data_quality_score', 0):.1f}/100")
        print(f"  - Themes identified: {', '.join(analysis.get('key_themes', []))}")

        print(f"\nWriter Agent:")
        print(f"  - Report sections: {len(report.keys())}")
        print(f"  - Total findings documented: {len(report.get('key_findings', []))}")

        print("\n" + "=" * 70)


# ============================================================================
# Main Execution
# ============================================================================

def main():
    """
    Main entry point for the multi-agent system demo
    """
    # Initialize the multi-agent system
    system = MultiAgentSystem()

    # Example 1: AI Research
    print("\n\n" + "#" * 70)
    print("DEMO 1: Researching Artificial Intelligence".center(70))
    print("#" * 70)

    results_ai = system.run_research_task("artificial intelligence")
    system.display_results(results_ai)

    # Wait between demos
    print("\n\n[Waiting 2 seconds before next demo...]")
    time.sleep(2)

    # Example 2: Climate Change Research
    print("\n\n" + "#" * 70)
    print("DEMO 2: Researching Climate Change".center(70))
    print("#" * 70)

    results_climate = system.run_research_task("climate change")
    system.display_results(results_climate)

    # Save results to JSON file
    print("\n\n" + "=" * 70)
    print("Saving results to JSON file...")

    output_file = "/vercel/sandbox/research_results.json"
    with open(output_file, 'w') as f:
        json.dump({
            "demo_1_ai": results_ai,
            "demo_2_climate": results_climate
        }, f, indent=2, default=str)

    print(f"✓ Results saved to: {output_file}")
    print("=" * 70)

    print("\n\n" + "=" * 70)
    print("MULTI-AGENT SYSTEM DEMO COMPLETED".center(70))
    print("=" * 70)
    print("\nKey Takeaways:")
    print("1. Coordinator Agent orchestrated the entire workflow")
    print("2. Research Agent gathered domain-specific information")
    print("3. Analyst Agent extracted insights from raw data")
    print("4. Writer Agent compiled comprehensive reports")
    print("5. All agents collaborated through message passing")
    print("\nThis demonstrates how multiple AI agents can work together")
    print("to solve complex tasks through specialization and coordination.")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
