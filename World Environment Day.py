import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Circle

fig, ax = plt.subplots(figsize=(6,6))
left_leaf = Ellipse((-1,0), 2, 1, angle=30, color='limegreen')
right_leaf = Ellipse((1,0), 2, 1, angle=-30, color='limegreen')
ax.add_patch(left_leaf)
ax.add_patch(right_leaf)
earth = Circle((0,1.5), 0.8, color='green', fill=False, linewidth=4)
ax.add_patch(earth)
ax.plot([0,0],[-1,0.5], linewidth=4)
ax.text(
    0, -2,"WORLD ENVIRONMENT DAY",
    fontsize=16, fontweight='bold',
    ha='center',color='green')
ax.set_xlim(-3,3),ax.set_ylim(-3,3)
ax.set_aspect('equal'),ax.axis('off')
plt.show()