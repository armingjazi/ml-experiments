import numpy as np
import matplotlib.pyplot as plt

def run():
    # Create figure with two subplots
    fig = plt.figure(figsize=(15, 6))

    # 2D Plot (Original Space)
    ax1 = fig.add_subplot(121)
    ax1.set_title('Original Space (2D)')

    # XOR points
    X = np.array([[0, 0], [0.0, 1], [1, 0], [1, 1]])
    y = np.array([0, 1, 1, 0])

    # Plot points with different colors based on output
    ax1.scatter(X[y==0, 0], X[y==0, 1], c='red', s=100, label='Output = 0')
    ax1.scatter(X[y==1, 0], X[y==1, 1], c='green', s=100, label='Output = 1')

    # Set axis labels and limits
    ax1.set_xlabel('x₁')
    ax1.set_ylabel('x₂')
    ax1.set_xlim(-0.2, 1.2)
    ax1.set_ylim(-0.2, 1.2)
    ax1.grid(True)
    ax1.legend()

    # 3D Plot (Transformed Space)
    ax2 = fig.add_subplot(122, projection='3d')
    ax2.set_title('Transformed Space (3D)')

    # Transform points to 3D by adding x₁x₂ feature
    x_3d = np.column_stack((X, X[:, 0] * X[:, 1]))

    # Plot 3D points
    ax2.scatter(x_3d[y==0, 0], x_3d[y==0, 1], x_3d[y==0, 2],
               c='red', s=100, label='Output = 0')
    ax2.scatter(x_3d[y==1, 0], x_3d[y==1, 1], x_3d[y==1, 2],
               c='green', s=100, label='Output = 1')

    # Create separating plane
    xx, yy = np.meshgrid(np.linspace(-0.2, 1.2, 10),
                         np.linspace(-0.2, 1.2, 10))

    # z = ax + by + c where a, b, c are coefficients for the separating plane
    z = 0.5 * (xx + yy) -.3  # This creates a plane that separates the points
    ax2.plot_surface(xx, yy, z, alpha=0.3, color='blue')

    # Add point annotations
    for i, (x, y, z) in enumerate(x_3d):
        ax2.text(x, y, z, f'({x:.0f},{y:.0f},{z:.0f})',
                 fontsize=8, horizontalalignment='right')

    # Set axis labels and limits
    ax2.set_xlabel('x₁')
    ax2.set_ylabel('x₂')
    ax2.set_zlabel('x₁x₂')
    ax2.set_xlim(-0.2, 1.2)
    ax2.set_ylim(-0.2, 1.2)
    ax2.set_zlim(-0.2, 1.2)

    # Adjust the view angle for better visualization
    ax2.view_init(elev=25, azim=25)

    # Add legend
    ax2.legend()

    plt.tight_layout()
    plt.show()

# main
if __name__ == "__main__":
    run()