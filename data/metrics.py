"""
Metrics tracking and analysis
"""
import pandas as pd
import numpy as np
from typing import Dict, Any, List
from pathlib import Path

class MetricsTracker:
    """Track and analyze simulation metrics"""

    def __init__(self):
        self.history: List[Dict[str, Any]] = []
        self.columns = [
            'step', 'total_energy', 'mean_radius', 'coverage', 'n_stats'
        ]

    def record(self, metrics: Dict[str, Any], step: int):
        """Record metrics for current step"""
        record = {'step': step, **metrics}
        self.history.append(record)

    def save(self, filename: str):
        """Save metrics to CSV"""
        df = pd.DataFrame(self.history)
        df.to_csv(filename, index=False)
        print(f"Metrics saved to {filename}")

        print("\n SIMULATION SUMMARY ")
        print(f"Total energy harvested: {df['total_energy'].iloc[-1]/1e18:.2f} E18 J")
        print(f"Final coverage: {df['coverage'].iloc[-1]:.2%}")
        print(f"Average power: {df['total_energy'].mean()/1e18:.2f} E18 J/step")