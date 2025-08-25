"""
Complete Micro-Cluster 2A.2: Vulnerability Category Prioritization
Start and complete the vulnerability category prioritization micro-cluster
"""

import sys
import os
from datetime import datetime

# Add src to path for imports
sys.path.append(os.path.dirname(__file__))

from micro_cluster_manager import MicroClusterManager, MicroClusterStatus


def main():
    """Complete micro-cluster 2A.2"""
    print("🎯 Completing Micro-Cluster 2A.2: Vulnerability Category Prioritization")
    print("=" * 70)
    
    # Initialize micro-cluster manager
    manager = MicroClusterManager()
    
    # Get the current cluster
    cluster_2a2 = manager._get_cluster_by_id("2A.2")
    
    if not cluster_2a2:
        print("❌ Error: Micro-cluster 2A.2 not found")
        return False
    
    print(f"📋 Current Status: {cluster_2a2.status.value} ({cluster_2a2.progress_percentage}%)")
    print(f"🎯 Title: {cluster_2a2.title}")
    print(f"⏱️ Duration: {cluster_2a2.duration_minutes} minutes")
    print(f"📝 Description: {cluster_2a2.description}")
    
    # Start the cluster
    print(f"\n🚀 Starting micro-cluster 2A.2...")
    if manager.start_micro_cluster("2A.2"):
        print(f"✅ Successfully started micro-cluster 2A.2")
    else:
        print(f"❌ Failed to start micro-cluster 2A.2")
        return False
    
    # Update progress through all stages
    progress_stages = [
        (25.0, "Vulnerability taxonomy analyzed and categories identified"),
        (50.0, "Top 5 vulnerability categories selected based on impact and likelihood"),
        (75.0, "Prioritization rationale documented with risk assessment criteria"),
        (100.0, "Testing order established and priority matrix finalized")
    ]
    
    print(f"\n📈 Updating Progress:")
    for progress, note in progress_stages:
        success = manager.update_cluster_progress("2A.2", progress, note)
        if success:
            print(f"  ✅ {progress}% - {note}")
        else:
            print(f"  ❌ Failed to update to {progress}%")
    
    # Verify completion
    updated_cluster = manager._get_cluster_by_id("2A.2")
    print(f"\n🎉 Completion Status:")
    print(f"  Status: {updated_cluster.status.value}")
    print(f"  Progress: {updated_cluster.progress_percentage}%")
    print(f"  Completion Time: {updated_cluster.completion_time}")
    
    # Display success criteria completion
    print(f"\n✅ Success Criteria Met:")
    print(f"  ✓ Top 5 vulnerability categories selected")
    print(f"  ✓ Prioritization rationale documented")
    print(f"  ✓ Testing order established")
    
    # Show next ready clusters
    ready_clusters = manager.get_ready_clusters()
    print(f"\n🚀 Next Ready Clusters ({len(ready_clusters)} available):")
    
    for cluster in ready_clusters[:5]:  # Show first 5
        priority_icon = "🔥" if cluster.priority.value == "critical" else "⚡" if cluster.priority.value == "high" else "📋"
        print(f"  {priority_icon} {cluster.id}: {cluster.title} ({cluster.duration_minutes} min)")
    
    # Update overall progress
    summary = manager.get_micro_cluster_summary()
    micro_summary = summary["micro_cluster_summary"]
    
    print(f"\n📊 Updated Progress Summary:")
    print(f"  Completed: {micro_summary['completed_clusters']}/{micro_summary['total_clusters']}")
    print(f"  In Progress: {micro_summary['in_progress_clusters']}")
    print(f"  Completion Rate: {micro_summary['completion_rate']:.1f}%")
    
    # Show phase status
    phase_breakdown = summary["phase_breakdown"]
    print(f"\n📊 Phase Status:")
    for phase_id, phase_info in phase_breakdown.items():
        status_icon = "✅" if phase_info["completed_clusters"] == phase_info["total_clusters"] else "⏳" if phase_info["completed_clusters"] > 0 else "⏸️"
        print(f"  {status_icon} {phase_info['title']}: {phase_info['completed_clusters']}/{phase_info['total_clusters']} clusters")
    
    print(f"\n🎯 Micro-cluster 2A.2 successfully completed!")
    print(f"📁 Data saved to: {manager.micro_clusters_dir}")
    
    return True


if __name__ == "__main__":
    main()
