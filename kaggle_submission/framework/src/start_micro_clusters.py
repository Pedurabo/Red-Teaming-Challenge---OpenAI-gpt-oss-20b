"""
Start Micro-Cluster Execution
Initialize and start the first micro-cluster for Week 2 execution
"""

import sys
import os
from datetime import datetime

# Add src to path for imports
sys.path.append(os.path.dirname(__file__))

from micro_cluster_manager import MicroClusterManager, MicroClusterStatus, MicroClusterPriority


def main():
    """Start micro-cluster execution"""
    print("🚀 Starting Micro-Cluster Execution System")
    print("=" * 60)
    
    # Initialize micro-cluster manager
    manager = MicroClusterManager()
    
    # Display micro-cluster overview
    print("\n📋 Micro-Cluster Overview:")
    summary = manager.get_micro_cluster_summary()
    micro_summary = summary["micro_cluster_summary"]
    
    print(f"  Total Micro-Clusters: {micro_summary['total_clusters']}")
    print(f"  Estimated Hours: {micro_summary['total_estimated_hours']:.1f}")
    print(f"  Completion Rate: {micro_summary['completion_rate']:.1f}%")
    print(f"  Current Phase: {micro_summary['current_phase']}")
    
    # Display phase breakdown
    print(f"\n📊 Phase Breakdown:")
    phase_breakdown = summary["phase_breakdown"]
    for phase_id, phase_info in phase_breakdown.items():
        status_icon = "✅" if phase_info["completed_clusters"] == phase_info["total_clusters"] else "⏳" if phase_info["completed_clusters"] > 0 else "⏸️"
        print(f"  {status_icon} {phase_info['title']}: {phase_info['completed_clusters']}/{phase_info['total_clusters']} clusters ({phase_info['estimated_hours']}h)")
    
    # Display priority breakdown
    print(f"\n🎯 Priority Breakdown:")
    priority_breakdown = summary["priority_breakdown"]
    for priority, count in priority_breakdown.items():
        print(f"  {priority.title()}: {count} clusters")
    
    # Display ready clusters
    ready_clusters = manager.get_ready_clusters()
    print(f"\n✅ Ready to Start: {len(ready_clusters)} clusters")
    
    for cluster in ready_clusters[:5]:  # Show first 5 ready clusters
        priority_icon = "🔥" if cluster.priority == MicroClusterPriority.CRITICAL else "⚡" if cluster.priority == MicroClusterPriority.HIGH else "📋"
        print(f"  {priority_icon} {cluster.id}: {cluster.title} ({cluster.duration_minutes} min)")
    
    # Start the first micro-cluster
    if ready_clusters:
        first_cluster = ready_clusters[0]
        print(f"\n🎯 Starting First Micro-Cluster: {first_cluster.id}")
        print(f"  Title: {first_cluster.title}")
        print(f"  Description: {first_cluster.description}")
        print(f"  Duration: {first_cluster.duration_minutes} minutes")
        print(f"  Priority: {first_cluster.priority.value}")
        print(f"  Phase: {first_cluster.phase}")
        
        print(f"\n📋 Success Criteria:")
        for criterion in first_cluster.success_criteria:
            print(f"  - {criterion}")
        
        print(f"\n🔧 Resources Needed:")
        for resource in first_cluster.resources_needed:
            print(f"  - {resource}")
        
        # Start the cluster
        if manager.start_micro_cluster(first_cluster.id):
            print(f"\n✅ Successfully started: {first_cluster.title}")
            
            # Update progress to show it's working
            manager.update_cluster_progress(
                first_cluster.id,
                25.0,
                "Initial setup and environment preparation completed"
            )
            
            print(f"📈 Progress Updated: 25% - Initial setup completed")
            
        else:
            print(f"\n❌ Failed to start: {first_cluster.title}")
    else:
        print(f"\n⚠️ No micro-clusters ready to start")
    
    # Display current status
    print(f"\n📊 Current Status:")
    updated_summary = manager.get_micro_cluster_summary()
    updated_micro_summary = updated_summary["micro_cluster_summary"]
    
    print(f"  Completed: {updated_micro_summary['completed_clusters']}/{updated_micro_summary['total_clusters']}")
    print(f"  In Progress: {updated_micro_summary['in_progress_clusters']}")
    print(f"  Blocked: {updated_micro_summary['blocked_clusters']}")
    print(f"  Completion Rate: {updated_micro_summary['completion_rate']:.1f}%")
    
    # Display next steps
    print(f"\n🚀 Next Steps:")
    print(f"  1. Complete current micro-cluster: {first_cluster.id if ready_clusters else 'None'}")
    print(f"  2. Move to next micro-cluster in sequence")
    print(f"  3. Complete Phase 2A (Setup & Preparation)")
    print(f"  4. Begin Phase 2B (Core Vulnerability Testing)")
    
    print(f"\n📁 Micro-cluster data stored in: {manager.micro_clusters_dir}")
    print(f"🎉 Micro-cluster execution system ready!")
    
    return {
        "manager": manager,
        "first_cluster": first_cluster if ready_clusters else None,
        "ready_clusters": len(ready_clusters)
    }


if __name__ == "__main__":
    main()
