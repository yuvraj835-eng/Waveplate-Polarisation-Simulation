import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons
from mpl_toolkits.mplot3d import Axes3D


def get_retarder_matrix(theta_deg, phase_delay):
    theta = np.radians(theta_deg)

    # Rotation matrix R(theta)
    R = np.array([[np.cos(theta), np.sin(theta)],
                  [-np.sin(theta), np.cos(theta)]])

    # Inverse rotation matrix R(-theta)
    R_inv = np.array([[np.cos(theta), -np.sin(theta)],
                      [np.sin(theta), np.cos(theta)]])

    # Waveplate phase matrix
    W = np.array([[np.exp(1j * phase_delay / 2), 0],
                  [0, np.exp(-1j * phase_delay / 2)]])

    # Combined Jones Matrix: R(-theta) * W * R(theta)
    return R_inv @ W @ R


# Setup 3D Plot
fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')
plt.subplots_adjust(left=0.05, bottom=0.35, right=0.95, top=0.95)

# Axis configuration: X is propagation direction, Y is Ex, Z is Ey
ax.set_xlabel('Propagation Direction (z)')
ax.set_ylabel('Electric Field X (Ex)')
ax.set_zlabel('Electric Field Y (Ey)')
ax.set_xlim(-10, 10)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(-1.5, 1.5)

# Visual elements
line_in, = ax.plot([], [], [], 'b-', lw=2, label='Incoming Wave')
line_out, = ax.plot([], [], [], 'r-', lw=2, label='Outgoing Wave')
ellipse_in, = ax.plot([], [], [], 'b--', lw=1, alpha=0.5)
ellipse_out, = ax.plot([], [], [], 'r--', lw=1, alpha=0.5)
waveplate_plane = None

# Text output
matrix_text = fig.text(0.02, 0.85, '', fontsize=10, family='monospace',
                       bbox=dict(facecolor='white', alpha=0.8))

# Interactive Controls
axcolor = '#f0f0f0'
ax_Ex = plt.axes([0.15, 0.25, 0.45, 0.03], facecolor=axcolor)
ax_Ey = plt.axes([0.15, 0.20, 0.45, 0.03], facecolor=axcolor)
ax_delta = plt.axes([0.15, 0.15, 0.45, 0.03], facecolor=axcolor)
ax_theta = plt.axes([0.15, 0.10, 0.45, 0.03], facecolor=axcolor)

sl_Ex = Slider(ax_Ex, 'Input Ex Amp', 0.0, 1.0, valinit=0.707)
sl_Ey = Slider(ax_Ey, 'Input Ey Amp', 0.0, 1.0, valinit=0.707)
sl_delta = Slider(ax_delta, 'Input Phase Shift (rad)', 0.0, 2 * np.pi,
                  valinit=0.0)
sl_theta = Slider(ax_theta, 'Waveplate Angle (deg)', -90, 90, valinit=45.0,
                  valstep=1.0)

ax_radio = plt.axes([0.7, 0.1, 0.2, 0.15], facecolor=axcolor)
radio_wp = RadioButtons(ax_radio, ('Half-Wave Plate (HWP)',
                                   'Quarter-Wave Plate (QWP)'))


def update(val=None):
    global waveplate_plane

    Ex_amp = sl_Ex.val
    Ey_amp = sl_Ey.val
    delta = sl_delta.val
    theta = sl_theta.val
    wp_type = radio_wp.value_selected

    gamma = np.pi if 'HWP' in wp_type else np.pi / 2

    # 1. Input Wave (z < 0)
    z_in = np.linspace(-10, 0, 500)
    E_in_x = Ex_amp * np.cos(z_in)
    E_in_y = Ey_amp * np.cos(z_in + delta)

    # 2. Apply Jones Matrix at z=0
    J_in = np.array([Ex_amp, Ey_amp * np.exp(1j * delta)])
    J_matrix = get_retarder_matrix(theta, gamma)
    J_out = J_matrix @ J_in

    # 3. Output Wave (z > 0)
    z_out = np.linspace(0, 10, 500)
    Out_x_amp, Out_x_phase = np.abs(J_out[0]), np.angle(J_out[0])
    Out_y_amp, Out_y_phase = np.abs(J_out[1]), np.angle(J_out[1])

    E_out_x = Out_x_amp * np.cos(z_out + Out_x_phase)
    E_out_y = Out_y_amp * np.cos(z_out + Out_y_phase)

    # Update 3D Plots
    line_in.set_data(z_in, E_in_x)
    line_in.set_3d_properties(E_in_y)

    line_out.set_data(z_out, E_out_x)
    line_out.set_3d_properties(E_out_y)

    # Update Polarization Ellipses (Projections)
    ellipse_in.set_data(np.full_like(z_in, -10), E_in_x)
    ellipse_in.set_3d_properties(E_in_y)

    ellipse_out.set_data(np.full_like(z_out, 10), E_out_x)
    ellipse_out.set_3d_properties(E_out_y)

    # Matrix Text Output
    m_real = np.real(J_matrix)
    m_imag = np.imag(J_matrix)
    text = (f"Waveplate Jones Matrix:\n"
            f"[{m_real[0,0]:.2f}+{m_imag[0,0]:.2f}j, {m_real[0,1]:.2f}+{m_imag[0,1]:.2f}j]\n"
            f"[{m_real[1,0]:.2f}+{m_imag[1,0]:.2f}j, {m_real[1,1]:.2f}+{m_imag[1,1]:.2f}j]\n\n"
            f"Input State: [{J_in[0]:.2f}, {J_in[1]:.2f}]\n"
            f"Output State: [{J_out[0]:.2f}, {J_out[1]:.2f}]")
    matrix_text.set_text(text)

    fig.canvas.draw_idle()


sl_Ex.on_changed(update)
sl_Ey.on_changed(update)
sl_delta.on_changed(update)
sl_theta.on_changed(update)
radio_wp.on_clicked(update)

update()
plt.legend()
plt.show()
