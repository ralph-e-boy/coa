import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.collections import PatchCollection
import matplotlib.colors as mcolors
import random
import math

# Set page config
st.set_page_config(page_title="Abstract Heraldic Generator", layout="wide")

# Color palettes
COLOR_PALETTES = {
    "Royal Classic": ["#FFD700", "#8B0000", "#000080", "#FFFFFF", "#4B0082"],
    "Forest Realm": ["#228B22", "#8B4513", "#FFD700", "#2F4F2F", "#F0E68C"],
    "Ocean Dynasty": ["#000080", "#4682B4", "#00CED1", "#F0F8FF", "#191970"],
    "Desert Kingdom": ["#D2691E", "#FF8C00", "#8B4513", "#FFDEAD", "#CD853F"],
    "Mystic Purple": ["#4B0082", "#8A2BE2", "#9370DB", "#E6E6FA", "#9400D3"],
    "Fire & Ice": ["#FF4500", "#FF6347", "#87CEEB", "#4682B4", "#F0F8FF"],
    "Monochrome": ["#000000", "#404040", "#808080", "#C0C0C0", "#FFFFFF"],
    "Sunset": ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A", "#98D8C8"],
    "Cyberpunk": ["#FF00FF", "#00FFFF", "#FF1493", "#00FF00", "#1E1E1E"],
    "Earth Tones": ["#8B7355", "#CD853F", "#DEB887", "#F4A460", "#D2691E"]
}

# Size mappings
SIZE_MAP = {
    "tiny": 0.05,
    "small": 0.1,
    "average": 0.15,
    "large": 0.2,
    "big": 0.3
}

def create_star(center, size, points=5):
    """Create a star shape"""
    outer_radius = size
    inner_radius = size * 0.4
    vertices = []
    for i in range(points * 2):
        angle = (i * np.pi / points) + np.pi/2
        if i % 2 == 0:
            r = outer_radius
        else:
            r = inner_radius
        x = center[0] + r * np.cos(angle)
        y = center[1] + r * np.sin(angle)
        vertices.append([x, y])
    return np.array(vertices)

def create_cross(center, size):
    """Create a cross shape"""
    w = size * 0.3
    l = size
    vertices = [
        [center[0]-w, center[1]+l], [center[0]+w, center[1]+l],
        [center[0]+w, center[1]+w], [center[0]+l, center[1]+w],
        [center[0]+l, center[1]-w], [center[0]+w, center[1]-w],
        [center[0]+w, center[1]-l], [center[0]-w, center[1]-l],
        [center[0]-w, center[1]-w], [center[0]-l, center[1]-w],
        [center[0]-l, center[1]+w], [center[0]-w, center[1]+w]
    ]
    return np.array(vertices)

def get_predefined_shape(shape_name, center, size):
    """Get a predefined shape"""
    if shape_name == "triangle":
        return np.array([[center[0], center[1]+size], 
                        [center[0]-size*0.866, center[1]-size*0.5], 
                        [center[0]+size*0.866, center[1]-size*0.5]])
    elif shape_name == "square":
        return np.array([[center[0]-size, center[1]-size], 
                        [center[0]+size, center[1]-size], 
                        [center[0]+size, center[1]+size], 
                        [center[0]-size, center[1]+size]])
    elif shape_name == "pentagon":
        return np.array([[center[0]+size*np.cos(2*np.pi*i/5+np.pi/2), 
                         center[1]+size*np.sin(2*np.pi*i/5+np.pi/2)] for i in range(5)])
    elif shape_name == "hexagon":
        return np.array([[center[0]+size*np.cos(2*np.pi*i/6), 
                         center[1]+size*np.sin(2*np.pi*i/6)] for i in range(6)])
    elif shape_name == "octagon":
        return np.array([[center[0]+size*np.cos(2*np.pi*i/8), 
                         center[1]+size*np.sin(2*np.pi*i/8)] for i in range(8)])
    elif shape_name == "star_5":
        return create_star(center, size, 5)
    elif shape_name == "star_8":
        return create_star(center, size, 8)
    elif shape_name == "diamond":
        return np.array([[center[0], center[1]+size*1.5], 
                        [center[0]-size, center[1]], 
                        [center[0], center[1]-size*1.5], 
                        [center[0]+size, center[1]]])
    elif shape_name == "cross":
        return create_cross(center, size)
    elif shape_name == "chevron":
        return np.array([[center[0]-size, center[1]-size], 
                        [center[0], center[1]], 
                        [center[0]+size, center[1]-size], 
                        [center[0]+size*0.5, center[1]-size*0.5], 
                        [center[0], center[1]-size], 
                        [center[0]-size*0.5, center[1]-size*0.5]])
    else:
        return generate_random_polygon(center, size, 5)

def generate_random_polygon(center, size, complexity):
    """Generate a random polygon with given complexity"""
    n_points = np.random.randint(3 + complexity, min(8 + complexity, 12))
    angles = np.sort(np.random.uniform(0, 2*np.pi, n_points))
    radius_variation = 0.3 + (1-min(complexity/10, 1)) * 0.5
    radii = size * np.random.uniform(radius_variation, 1, n_points)
    
    points = []
    for angle, r in zip(angles, radii):
        x = center[0] + r * np.cos(angle)
        y = center[1] + r * np.sin(angle)
        points.append([x, y])
    
    return np.array(points)

def create_heraldic_field(field_type, colors, ax):
    """Create traditional heraldic field divisions"""
    if field_type == "Plain":
        return
    elif field_type == "Per Pale":
        # Vertical split
        ax.add_patch(patches.Rectangle((0, 0), 0.5, 1, facecolor=colors[0], alpha=0.4))
        ax.add_patch(patches.Rectangle((0.5, 0), 0.5, 1, facecolor=colors[1], alpha=0.4))
    elif field_type == "Per Fess":
        # Horizontal split
        ax.add_patch(patches.Rectangle((0, 0.5), 1, 0.5, facecolor=colors[0], alpha=0.4))
        ax.add_patch(patches.Rectangle((0, 0), 1, 0.5, facecolor=colors[1], alpha=0.4))
    elif field_type == "Quarterly":
        # Four quarters
        ax.add_patch(patches.Rectangle((0, 0.5), 0.5, 0.5, facecolor=colors[0], alpha=0.4))
        ax.add_patch(patches.Rectangle((0.5, 0.5), 0.5, 0.5, facecolor=colors[1], alpha=0.4))
        ax.add_patch(patches.Rectangle((0, 0), 0.5, 0.5, facecolor=colors[1], alpha=0.4))
        ax.add_patch(patches.Rectangle((0.5, 0), 0.5, 0.5, facecolor=colors[0], alpha=0.4))
    elif field_type == "Per Bend":
        # Diagonal split
        bend = patches.Polygon([[0, 0], [1, 0], [1, 1]], facecolor=colors[0], alpha=0.4)
        ax.add_patch(bend)
        bend2 = patches.Polygon([[0, 0], [0, 1], [1, 1]], facecolor=colors[1], alpha=0.4)
        ax.add_patch(bend2)
    elif field_type == "Per Chevron":
        # Chevron division
        chevron = patches.Polygon([[0, 0], [0.5, 0.7], [1, 0], [1, 1], [0, 1]],
                                 facecolor=colors[0], alpha=0.4)
        ax.add_patch(chevron)
        chevron2 = patches.Polygon([[0, 0], [0.5, 0.7], [1, 0]],
                                  facecolor=colors[1], alpha=0.4)
        ax.add_patch(chevron2)

def create_background_pattern(pattern_type, colors, ax):
    """Create background patterns"""
    if pattern_type == "None":
        return
    elif pattern_type == "Quarterly":
        ax.add_patch(patches.Rectangle((0, 0.5), 0.5, 0.5, facecolor=colors[0], alpha=0.3))
        ax.add_patch(patches.Rectangle((0.5, 0), 0.5, 0.5, facecolor=colors[0], alpha=0.3))
    elif pattern_type == "Chevron":
        for i in range(3):
            y = i * 0.33
            chevron = patches.Polygon([[0, y], [0.5, y+0.2], [1, y],
                                      [1, y+0.1], [0.5, y+0.3], [0, y+0.1]],
                                    facecolor=colors[i % len(colors)], alpha=0.2)
            ax.add_patch(chevron)
    elif pattern_type == "Diagonal":
        for i in range(5):
            x = i * 0.3 - 0.3
            stripe = patches.Polygon([[x, 0], [x+0.2, 0], [x+0.5, 1], [x+0.3, 1]],
                                   facecolor=colors[i % len(colors)], alpha=0.2)
            ax.add_patch(stripe)
    elif pattern_type == "Radial":
        for i in range(8):
            angle1 = i * np.pi / 4
            angle2 = (i + 1) * np.pi / 4
            wedge = patches.Wedge((0.5, 0.5), 0.7, np.degrees(angle1), np.degrees(angle2),
                                 facecolor=colors[i % len(colors)], alpha=0.2)
            ax.add_patch(wedge)
    elif pattern_type == "Grid":
        for i in range(3):
            for j in range(3):
                rect = patches.Rectangle((i/3, j/3), 1/3, 1/3,
                                        facecolor=colors[(i+j) % len(colors)], alpha=0.15)
                ax.add_patch(rect)

def get_heraldic_positions(field_type, n_charges):
    """Get proper heraldic positions based on field type and number of charges"""
    positions = []

    if field_type == "Plain":
        if n_charges == 1:
            positions = [(0.5, 0.5)]  # Fess point
        elif n_charges == 2:
            positions = [(0.3, 0.5), (0.7, 0.5)]  # Dexter and sinister
        elif n_charges == 3:
            positions = [(0.5, 0.75), (0.3, 0.35), (0.7, 0.35)]  # Chief and base
        elif n_charges == 4:
            positions = [(0.3, 0.75), (0.7, 0.75), (0.3, 0.35), (0.7, 0.35)]
        else:
            positions = [(0.5, 0.8), (0.25, 0.6), (0.75, 0.6), (0.25, 0.3), (0.75, 0.3)]

    elif field_type == "Per Pale":
        # Charges centered in each half - left side (0-0.5) and right side (0.5-1.0)
        left_positions = [(0.25, 0.6), (0.25, 0.4)]  # Center of left half
        right_positions = [(0.75, 0.6), (0.75, 0.4)]  # Center of right half
        positions = (left_positions + right_positions)[:n_charges]

    elif field_type == "Per Fess":
        # Charges centered in each half - top half (0.5-1.0) and bottom half (0-0.5)
        top_positions = [(0.3, 0.75), (0.7, 0.75)]  # Center of top half
        bottom_positions = [(0.3, 0.25), (0.7, 0.25)]  # Center of bottom half
        positions = (top_positions + bottom_positions)[:n_charges]

    elif field_type == "Quarterly":
        # Each charge perfectly centered in its quarter
        quarter_positions = [
            (0.25, 0.75),   # Top-left quarter center
            (0.75, 0.75),   # Top-right quarter center
            (0.25, 0.25),   # Bottom-left quarter center
            (0.75, 0.25)    # Bottom-right quarter center
        ]
        positions = quarter_positions[:n_charges]

    elif field_type == "Per Bend":
        # Charges positioned within the bend divisions
        # Upper triangle and lower triangle
        upper_positions = [(0.7, 0.7), (0.85, 0.85)]  # Upper triangle
        lower_positions = [(0.3, 0.3), (0.15, 0.15)]  # Lower triangle
        positions = (upper_positions + lower_positions)[:n_charges]

    elif field_type == "Per Chevron":
        # Charges in chevron formation - one in upper area, rest in lower chevron
        if n_charges <= 3:
            positions = [(0.5, 0.85), (0.3, 0.35), (0.7, 0.35)][:n_charges]  # Upper field and lower chevron
        else:
            positions = [(0.5, 0.85), (0.25, 0.4), (0.75, 0.4), (0.35, 0.2), (0.65, 0.2)][:n_charges]

    return positions[:n_charges]

def adjust_size_for_field(field_type, size, position):
    """Adjust charge size to fit properly within field divisions"""
    x, y = position

    if field_type == "Quarterly":
        # Make charges smaller in quarterly fields since space is limited
        return size * 0.7
    elif field_type == "Per Pale":
        # Slightly smaller for vertical divisions
        return size * 0.8
    elif field_type == "Per Fess":
        # Slightly smaller for horizontal divisions
        return size * 0.8
    elif field_type == "Per Bend":
        # Smaller for diagonal divisions
        return size * 0.6
    elif field_type == "Per Chevron":
        # Variable size based on position
        if y > 0.7:  # Upper area
            return size * 0.6
        else:  # Lower chevron area
            return size * 0.7
    else:
        return size

def generate_heraldic_composition(palette, arrangement, strictness, bg_pattern, shape_mode, selected_shapes, size_choice, heraldic_mode="Classic", field_type="Plain"):
    """Generate the main heraldic composition"""
    fig, ax = plt.subplots(figsize=(8, 10))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off')

    # Background
    ax.add_patch(patches.Rectangle((0, 0), 1, 1, facecolor='#F5F5DC'))

    # Apply heraldic field if in heraldic mode
    if heraldic_mode == "Heraldic" and field_type != "Plain":
        create_heraldic_field(field_type, palette, ax)
    # Otherwise apply background pattern
    elif bg_pattern != "None":
        create_background_pattern(bg_pattern, palette, ax)

    # Border - always present in heraldic mode, or if strict rules
    if heraldic_mode == "Heraldic" or strictness > 0.8:
        border = patches.Rectangle((0.05, 0.05), 0.9, 0.9,
                                 linewidth=3, edgecolor=palette[0], facecolor='none')
        ax.add_patch(border)

    # Determine number and placement of shapes
    if heraldic_mode == "Heraldic":
        # Use proper heraldic positions and limited charges
        n_shapes = np.random.randint(1, 6)  # Traditional heraldic charge counts
        positions = get_heraldic_positions(field_type, n_shapes)
    elif arrangement < 0.3:  # Wacky
        n_shapes = np.random.randint(5, 15)
        positions = [(np.random.uniform(0.1, 0.9), np.random.uniform(0.1, 0.9))
                    for _ in range(n_shapes)]
    elif arrangement < 0.7:  # Mixed
        n_shapes = np.random.randint(4, 8)
        # Some structured, some random
        positions = []
        for i in range(n_shapes):
            if i < n_shapes // 2:
                # Structured positions
                x = 0.5 + (i - n_shapes//4) * 0.2
                y = 0.5 + (i % 2 - 0.5) * 0.3
            else:
                # Random positions
                x = np.random.uniform(0.2, 0.8)
                y = np.random.uniform(0.2, 0.8)
            positions.append((x, y))
    else:  # Ordered
        n_shapes = 5
        # Traditional heraldic positions
        positions = [
            (0.5, 0.7),  # Chief
            (0.3, 0.5),  # Dexter
            (0.7, 0.5),  # Sinister
            (0.5, 0.5),  # Fess point
            (0.5, 0.3),  # Base
        ]
    
    # Get size value
    size_value = SIZE_MAP[size_choice]
    
    # Generate and place shapes
    for i, (x, y) in enumerate(positions[:n_shapes]):
        # Size variation - less variation in heraldic mode
        if heraldic_mode == "Heraldic":
            size = size_value * np.random.uniform(0.9, 1.1)  # Minimal variation
            # Adjust size to fit within field divisions
            size = adjust_size_for_field(field_type, size, (x, y))
        else:
            size = size_value * np.random.uniform(0.7, 1.3) if arrangement < 0.5 else size_value

        # Get shape
        if heraldic_mode == "Heraldic":
            # Prefer traditional heraldic shapes
            heraldic_shapes = ["triangle", "square", "pentagon", "hexagon", "star_5", "diamond", "cross", "chevron"]
            if shape_mode == "Predefined" and selected_shapes:
                shape_name = selected_shapes[i % len(selected_shapes)]
            else:
                shape_name = random.choice(heraldic_shapes)
            shape = get_predefined_shape(shape_name, (x, y), size)
        elif shape_mode == "Random":
            if random.random() < 0.5:
                shape_name = random.choice(list(selected_shapes))
                shape = get_predefined_shape(shape_name, (x, y), size)
            else:
                shape = generate_random_polygon((x, y), size, int(5 * (1 - strictness)))
        elif shape_mode == "Predefined":
            shape_name = selected_shapes[i % len(selected_shapes)]
            shape = get_predefined_shape(shape_name, (x, y), size)
        else:  # Choose for me
            complexity = int(5 * (1 - strictness))
            shape = generate_random_polygon((x, y), size, complexity)

        # Apply rotation for variety - minimal rotation in heraldic mode
        if heraldic_mode == "Heraldic":
            # Only allow rotation in multiples of 45 degrees for proper heraldic look
            angle = random.choice([0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi, 5*np.pi/4, 3*np.pi/2, 7*np.pi/4])
        elif arrangement < 0.5:
            angle = np.random.uniform(0, 2*np.pi)
        else:
            angle = 0

        if angle != 0:
            rotation = np.array([[np.cos(angle), -np.sin(angle)],
                               [np.sin(angle), np.cos(angle)]])
            center = np.mean(shape, axis=0)
            shape = (shape - center) @ rotation + center

        # Create patch with color
        color = palette[i % len(palette)]

        # Heraldic mode always has borders, others follow strictness
        has_border = heraldic_mode == "Heraldic" or strictness > 0.5

        polygon = patches.Polygon(shape, facecolor=color,
                                edgecolor='black' if has_border else 'none',
                                linewidth=2 if has_border else 1,
                                alpha=0.9)
        ax.add_patch(polygon)
    
    return fig

# Streamlit UI
st.title("🛡️ Abstract Heraldic Generator")
st.markdown("*Create unique geometric coats of arms with customizable rules and aesthetics*")

# Sidebar controls
with st.sidebar:
    st.header("⚙️ Design Controls")
    
    # Color scheme
    st.subheader("🎨 Color Palette")
    palette_name = st.selectbox("Choose palette:", list(COLOR_PALETTES.keys()))
    custom_colors = st.checkbox("Custom colors")
    
    if custom_colors:
        cols = st.columns(3)
        custom_palette = []
        for i in range(5):
            with cols[i % 3]:
                color = st.color_picker(f"Color {i+1}", COLOR_PALETTES[palette_name][i])
                custom_palette.append(color)
        selected_palette = custom_palette
    else:
        selected_palette = COLOR_PALETTES[palette_name]
    
    # Shapes
    st.subheader("🔷 Shape Selection")
    shape_mode = st.radio("Shape mode:", ["Predefined", "Random", "Choose for me"])
    
    available_shapes = ["triangle", "square", "pentagon", "hexagon", "octagon", 
                       "star_5", "star_8", "diamond", "cross", "chevron"]
    
    if shape_mode == "Predefined":
        selected_shapes = st.multiselect("Select shapes:", available_shapes, 
                                        default=["triangle", "hexagon", "star_5"])
        if not selected_shapes:
            selected_shapes = ["triangle"]
    elif shape_mode == "Random":
        selected_shapes = available_shapes
    else:
        selected_shapes = []
    
    # Size
    st.subheader("📏 Shape Size")
    size_choice = st.select_slider("Size:", 
                                  options=["tiny", "small", "average", "large", "big"],
                                  value="average")
    
    # Heraldic Mode
    st.subheader("🛡️ Composition Style")
    heraldic_mode = st.radio("Style:", ["Classic", "Heraldic"])

    if heraldic_mode == "Heraldic":
        field_type = st.selectbox("Heraldic Field:",
                                 ["Plain", "Per Pale", "Per Fess", "Quarterly",
                                  "Per Bend", "Per Chevron"])
    else:
        field_type = "Plain"

    # Arrangement (only show if not in heraldic mode)
    if heraldic_mode == "Classic":
        st.subheader("📐 Arrangement")
        arrangement = st.slider("Wacky ← → Ordered", 0.0, 1.0, 0.5)
    else:
        arrangement = 1.0  # Always ordered in heraldic mode
    
    # Rule strictness
    st.subheader("📜 Heraldic Rules")
    strictness = st.slider("Loose ← → Strict", 0.0, 1.0, 0.5)
    
    # Background pattern
    st.subheader("🎭 Background Pattern")
    bg_pattern = st.selectbox("Pattern:", 
                             ["None", "Quarterly", "Chevron", "Diagonal", "Radial", "Grid"])
    
    # Generate button
    generate = st.button("🎲 Generate New Design", type="primary", use_container_width=True)

# Main area
col1, col2 = st.columns([2, 1])

with col1:
    if generate or 'generated' not in st.session_state:
        fig = generate_heraldic_composition(
            selected_palette, arrangement, strictness, bg_pattern,
            shape_mode, selected_shapes, size_choice, heraldic_mode, field_type
        )
        st.pyplot(fig)
        st.session_state['generated'] = True
        plt.close()

with col2:
    st.markdown("### 📊 Current Settings")
    arrangement_text = 'Wacky' if arrangement < 0.3 else 'Mixed' if arrangement < 0.7 else 'Ordered'
    if heraldic_mode == "Heraldic":
        arrangement_text = "Heraldic"

    st.markdown(f"""
    **Composition:** {heraldic_mode}
    **Palette:** {palette_name}
    **Shape Mode:** {shape_mode}
    **Size:** {size_choice}
    **Arrangement:** {arrangement_text}
    **Rules:** {'Loose' if strictness < 0.3 else 'Moderate' if strictness < 0.7 else 'Strict'}
    **Field/Pattern:** {field_type if heraldic_mode == "Heraldic" else bg_pattern}
    """)

    st.markdown("### 💡 Tips")
    if heraldic_mode == "Heraldic":
        st.markdown("""
        - **Heraldic mode** follows traditional coat of arms principles
        - **Field divisions** create structured backgrounds
        - **Per Pale** = vertical split, **Per Fess** = horizontal split
        - **Quarterly** = four sections, **Per Bend** = diagonal
        - Charges are placed in proper heraldic positions
        """)
    else:
        st.markdown("""
        - **Strict rules** add borders and enforce symmetry
        - **Wacky arrangement** creates chaotic, artistic compositions
        - **Ordered arrangement** follows traditional heraldic positions
        - Mix different patterns and palettes for unique effects
        """)

    if heraldic_mode == "Heraldic":
        st.info("🛡️ Heraldic mode: Creating proper coat of arms compositions!")
    elif strictness > 0.7:
        st.info("🛡️ Strict mode: Following traditional heraldic principles")
    elif arrangement < 0.3:
        st.info("🎨 Wacky mode: Embracing creative chaos!")
