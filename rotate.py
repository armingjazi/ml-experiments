from io import BytesIO

import numpy as np
import matplotlib.pyplot as plt
from imageio.v2 import mimsave
from imageio.v3 import imread


def create_rotating_xor_gif(filename='xor_rotation.gif', frames=72, duration=0.1):
    """
    Create a rotating GIF of the 3D XOR visualization

    Parameters:
    - filename: output GIF filename
    - frames: number of frames for the rotation (default: 72 for 5° steps)
    - duration: duration for each frame in seconds
    """
    fig_size = (8, 8)
    dpi = 100

    # Create the data
    x_input = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y_input = np.array([0, 1, 1, 0])
    x_3d = np.column_stack((x_input, x_input[:, 0] * x_input[:, 1]))

    # Create mesh for the separating plane
    xx, yy = np.meshgrid(np.linspace(-0.2, 1.2, 10),
                         np.linspace(-0.2, 1.2, 10))
    z = 0.5 * (xx + yy) - 0.2

    # List to store frames
    frame_images = []

    # Create frames with different viewing angles
    for angle in np.linspace(0, 360, frames):
        # Create figure and 3D axis
        fig = plt.figure(figsize=fig_size, dpi=dpi)
        ax = fig.add_subplot(111, projection='3d')

        # Plot the points
        ax.scatter(x_3d[y_input == 0, 0], x_3d[y_input == 0, 1], x_3d[y_input == 0, 2],
                   c='red', s=100, label='Output = 0')
        ax.scatter(x_3d[y_input == 1, 0], x_3d[y_input == 1, 1], x_3d[y_input == 1, 2],
                   c='green', s=100, label='Output = 1')

        # Plot the separating plane
        ax.plot_surface(xx, yy, z, alpha=0.3, color='blue')

        # Add point annotations
        for i, (x_a, y_a, z_a) in enumerate(x_3d):
            ax.text(x_a, y_a, z_a, f'({x_a:.0f},{y_a:.0f},{z_a:.0f})',
                    fontsize=8, horizontalalignment='right')

        # Set labels and limits
        ax.set_xlabel('x₁')
        ax.set_ylabel('x₂')
        ax.set_zlabel('x₁x₂')
        ax.set_xlim(-0.2, 1.2)
        ax.set_ylim(-0.2, 1.2)
        ax.set_zlim(-0.2, 1.2)

        # Set the view angle
        ax.view_init(elev=25, azim=angle)

        # Add title and legend
        ax.set_title('3D XOR Visualization')
        ax.legend()

        # Tight layout to maximize plot size
        plt.tight_layout(pad=1.5)

        # Save figure to buffer
        buf = BytesIO()
        plt.savefig(buf, format='png', dpi=dpi, bbox_inches=None)
        buf.seek(0)

        # Read image from buffer
        image = imread(buf)
        frame_images.append(image)

        # Close buffer and figure to free memory
        buf.close()
        plt.close()

    # Save frames as GIF
    mimsave(filename, frame_images, duration=duration, loop=0)
    print(f"GIF saved as {filename}")


if __name__ == "__main__":
    create_rotating_xor_gif(
        filename='custom_xor.gif',
        frames=90,  # More frames for smoother rotation
        duration=0.05  # Faster rotation
    )