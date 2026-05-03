import time
import random

def simulate_slurm():

    print("=" * 60)
    print(" AgroVision AI - SLURM Job Submission ")
    print("=" * 60)

    slurm_script = """
#!/bin/bash
#SBATCH --job-name=plant_disease_training
#SBATCH --output=agrovision_output.log
#SBATCH --error=agrovision_error.log
#SBATCH --gres=gpu:1
#SBATCH --mem=8G
#SBATCH --time=00:10:00
#SBATCH --partition=gpu
"""

    print(slurm_script)

    print("[INFO] Loading AgroVision Dataset...")
    time.sleep(1)

    print("[INFO] Training Plant Disease Detection Model...\n")

    losses = [0.91,0.84,0.76,0.65,0.57,0.48,0.39,0.29,0.20,0.13]
    accs = [61,65,69,73,77,82,86,90,93,96]

    for i in range(10):

        time.sleep(0.4)

        print(
            f"Epoch [{i+1}/10] "
            f"Loss: {losses[i]:.2f} "
            f"Accuracy: {accs[i]}%"
        )

    print("\n[INFO] Saving trained model...")
    time.sleep(1)

    print("Model saved as agrovision_model.pth")

    print("\n[SUCCESS] SLURM simulation completed successfully")

simulate_slurm()