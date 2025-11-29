"""
CLI tool for EvacGen MVP
Simple command-line interface for generating evacuation instructions.
"""

import argparse
import sys
import os
from rules import generate_structured_steps, get_available_hazards
from llm_rewriter import rewrite_with_llm, rewrite_with_llm_fallback


def main():
    parser = argparse.ArgumentParser(
        description="EvacGen MVP - Generate evacuation instructions from command line"
    )
    parser.add_argument(
        "hazard",
        type=str,
        help="Type of hazard (e.g., earthquake, wildfire, flood)"
    )
    parser.add_argument(
        "-s", "--severity",
        type=str,
        choices=["low", "medium", "high"],
        default="medium",
        help="Severity level (default: medium)"
    )
    parser.add_argument(
        "--no-llm",
        action="store_true",
        help="Skip LLM rewriting (use formatted raw steps)"
    )
    parser.add_argument(
        "--list-hazards",
        action="store_true",
        help="List all available hazard types"
    )
    
    args = parser.parse_args()
    
    # List hazards if requested
    if args.list_hazards:
        hazards = get_available_hazards()
        print("\nAvailable hazard types:")
        print("-" * 40)
        for i, hazard in enumerate(hazards, 1):
            print(f"{i:2}. {hazard.replace('_', ' ').title()}")
        print()
        return
    
    # Generate instructions
    try:
        print(f"\n🌪️  Generating evacuation instructions for {args.hazard} (Severity: {args.severity})...\n")
        
        # Generate structured steps
        structured = generate_structured_steps(args.hazard, args.severity)
        
        # Rewrite with LLM or use fallback
        if args.no_llm:
            instructions = rewrite_with_llm_fallback(structured)
        else:
            try:
                instructions = rewrite_with_llm(structured)
            except Exception as e:
                print(f"⚠️  LLM rewriting failed: {e}", file=sys.stderr)
                print("📝 Using formatted raw steps instead...\n", file=sys.stderr)
                instructions = rewrite_with_llm_fallback(structured)
        
        # Display results
        print("=" * 60)
        print("EVACUATION INSTRUCTIONS")
        print("=" * 60)
        print(f"Hazard: {structured['hazard'].replace('_', ' ').title()}")
        print(f"Severity: {structured['severity'].upper()}")
        print("=" * 60)
        print()
        print(instructions)
        print()
        print("=" * 60)
        print(f"Source: FEMA Ready.gov & American Red Cross")
        print("=" * 60)
        print()
        
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

