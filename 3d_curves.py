import numpy as np
import plotly.graph_objects as go

# Generate 3D curve data
t = np.linspace(0, 4 * np.pi, 100)
x = np.cos(t)
y = np.sin(t)
z = t

# Determine axis ranges
axis_range = 4 * np.pi  # adjust based on your data

fig = go.Figure()

# Add your 3D curve
fig.add_trace(
    go.Scatter3d(
        x=x, y=y, z=z, mode="lines", line=dict(color="blue", width=4), name="Curve"
    )
)

# Add X-axis line
fig.add_trace(
    go.Scatter3d(
        x=[-1.1, 1.1],
        y=[0, 0],
        z=[0, 0],
        mode="lines",
        line=dict(color="black", width=3),
        name="X-axis",
        showlegend=False,
    )
)

# Add Y-axis line
fig.add_trace(
    go.Scatter3d(
        x=[0, 0],
        y=[-1.1, 1.1],
        z=[0, 0],
        mode="lines",
        line=dict(color="black", width=3),
        name="Y-axis",
        showlegend=False,
    )
)

# Add Z-axis line
fig.add_trace(
    go.Scatter3d(
        x=[0, 0],
        y=[0, 0],
        z=[0, 1.1 * axis_range],
        mode="lines",
        line=dict(color="black", width=3),
        name="Z-axis",
        showlegend=False,
    )
)

fig.update_layout(
    scene=dict(
        xaxis=dict(showgrid=False, showbackground=False, visible=False),
        yaxis=dict(showgrid=False, showbackground=False, visible=False),
        zaxis=dict(showgrid=False, showbackground=False, visible=False),
    )
)

fig.show()
