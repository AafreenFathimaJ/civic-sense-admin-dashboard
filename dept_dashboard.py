import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import numpy as np

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Civic Analytics Portal",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- THEME MANAGEMENT ----------------
if 'theme' not in st.session_state:
    st.session_state.theme = 'light'

def toggle_theme():
    st.session_state.theme = 'dark' if st.session_state.theme == 'light' else 'light'

# ---------------- CUSTOM CSS ----------------
def load_css():
    theme = st.session_state.theme
    
    if theme == 'light':
        bg_primary = '#f8f9fa'
        bg_secondary = '#ffffff'
        text_primary = '#212529'
        text_secondary = '#6c757d'
        border_color = '#dee2e6'
        header_bg = 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
        kpi_shadow = 'rgba(0, 0, 0, 0.1)'
        card_hover = '#f1f3f5'
    else:
        bg_primary = '#1a1a2e'
        bg_secondary = '#16213e'
        text_primary = '#eef1f5'
        text_secondary = '#a8b2c4'
        border_color = '#2a2f42'
        header_bg = 'linear-gradient(135deg, #4a5568 0%, #2d3748 100%)'
        kpi_shadow = 'rgba(0, 0, 0, 0.3)'
        card_hover = '#1f2937'
    
    st.markdown(f"""
    <style>
        /* Global Styles */
        .stApp {{
            background-color: {bg_primary};
        }}
        
        /* Hide Streamlit branding */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        
        /* Header Styles */
        .dashboard-header {{
            background: {header_bg};
            padding: 2rem;
            border-radius: 15px;
            color: white;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 4px 15px {kpi_shadow};
        }}
        
        .dashboard-header h1 {{
            margin: 0;
            font-size: 2.5rem;
            font-weight: 700;
        }}
        
        .dept-badge {{
            background-color: rgba(255, 255, 255, 0.2);
            padding: 0.5rem 1.5rem;
            border-radius: 25px;
            display: inline-block;
            margin-top: 1rem;
            font-size: 1.1rem;
            font-weight: 500;
        }}
        
        /* KPI Card Styles */
        .kpi-card {{
            background: {bg_secondary};
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: 0 2px 8px {kpi_shadow};
            border: 1px solid {border_color};
            text-align: center;
            transition: all 0.3s ease;
            height: 100%;
        }}
        
        .kpi-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 4px 15px {kpi_shadow};
            background: {card_hover};
        }}
        
        .kpi-icon {{
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
        }}
        
        .kpi-value {{
            font-size: 2rem;
            font-weight: 700;
            color: {text_primary};
            margin: 0.5rem 0;
        }}
        
        .kpi-label {{
            font-size: 0.95rem;
            color: {text_secondary};
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        /* Tab Styles */
        .stTabs [data-baseweb="tab-list"] {{
            gap: 2rem;
            background-color: {bg_secondary};
            padding: 1rem;
            border-radius: 10px;
            border: 1px solid {border_color};
        }}
        
        .stTabs [data-baseweb="tab"] {{
            height: 50px;
            padding: 0 2rem;
            background-color: transparent;
            border-radius: 8px;
            color: {text_secondary};
            font-weight: 600;
        }}
        
        .stTabs [aria-selected="true"] {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }}
        
        /* Sidebar Styles */
        [data-testid="stSidebar"] {{
            background-color: {bg_secondary};
            border-right: 1px solid {border_color};
        }}
        
        [data-testid="stSidebar"] .element-container {{
            color: {text_primary};
        }}
        
        /* Metric Styles */
        [data-testid="stMetric"] {{
            background-color: {bg_secondary};
            padding: 1rem;
            border-radius: 8px;
            border: 1px solid {border_color};
        }}
        
        /* Expander Styles */
        .streamlit-expanderHeader {{
            background-color: {bg_secondary};
            border: 1px solid {border_color};
            border-radius: 8px;
            color: {text_primary};
        }}
        
        .streamlit-expanderHeader:hover {{
            background-color: {card_hover};
        }}
        
        /* Progress Bar */
        .stProgress > div > div > div > div {{
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        }}
        
        /* Text Colors */
        h1, h2, h3, h4, h5, h6, p, span, div {{
            color: {text_primary} !important;
        }}
        
        .st-emotion-cache-16idsys p {{
            color: {text_secondary} !important;
        }}
        
        /* Welcome Screen */
        .welcome-container {{
            background: {bg_secondary};
            padding: 3rem;
            border-radius: 15px;
            text-align: center;
            margin-top: 3rem;
            border: 1px solid {border_color};
            box-shadow: 0 4px 15px {kpi_shadow};
        }}
        
        .welcome-container h1 {{
            color: {text_primary};
            margin-bottom: 1rem;
        }}
        
        .welcome-container p {{
            color: {text_secondary};
            font-size: 1.2rem;
        }}
        
        /* Theme Toggle Button */
        .theme-toggle {{
            position: fixed;
            top: 1rem;
            right: 1rem;
            z-index: 999;
            background: {bg_secondary};
            border: 1px solid {border_color};
            border-radius: 50px;
            padding: 0.5rem 1rem;
            cursor: pointer;
            box-shadow: 0 2px 8px {kpi_shadow};
        }}
        
        /* Select Box */
        .stSelectbox > div > div {{
            background-color: {bg_secondary};
            border-color: {border_color};
            color: {text_primary};
        }}
        
        /* Date Input */
        .stDateInput > div > div {{
            background-color: {bg_secondary};
            border-color: {border_color};
            color: {text_primary};
        }}
    </style>
    """, unsafe_allow_html=True)

# ---------------- SYNTHETIC DATA GENERATION ----------------
@st.cache_data(ttl=300)
def generate_synthetic_data(dept_name):
    """Generate synthetic complaint data for the department"""
    np.random.seed(42)
    
    dept_config = {
        "Municipality": {
            "categories": ["Garbage Collection", "Street Lights", "Water Supply", "Drainage", "Park Maintenance", "Noise Complaint", "Building Permit", "Tax Issues"],
            "locations": ["Zone A", "Zone B", "Zone C", "Zone D", "Downtown", "Suburb North", "Suburb South"],
            "count": 150
        },
        "PWD - Public Works": {
            "categories": ["Road Repair", "Pothole", "Bridge Maintenance", "Sidewalk Issue", "Storm Drain", "Public Building", "Construction Delay"],
            "locations": ["Highway 1", "Main Street", "Park Avenue", "Industrial Area", "Residential Block A", "Commercial District"],
            "count": 120
        },
        "Electricity Board": {
            "categories": ["Power Outage", "Voltage Fluctuation", "Meter Issue", "Billing Error", "New Connection", "Line Damage", "Transformer Fault"],
            "locations": ["Sector 1", "Sector 2", "Sector 3", "Sector 4", "Industrial Zone", "Rural Area"],
            "count": 180
        },
        "Roadways Department": {
            "categories": ["Bus Delay", "Route Change", "Bus Stop Issue", "Driver Complaint", "Overcrowding", "Safety Concern", "Schedule Issue"],
            "locations": ["Route 101", "Route 202", "Route 303", "Terminal A", "Terminal B", "Central Station"],
            "count": 100
        },
        "Railways": {
            "categories": ["Train Delay", "Platform Issue", "Ticketing", "Cleanliness", "Safety", "Track Maintenance", "Facility Issue"],
            "locations": ["Central Station", "East Station", "West Station", "North Terminal", "South Junction"],
            "count": 130
        }
    }
    
    config = dept_config.get(dept_name, dept_config["Municipality"])
    num_complaints = config["count"]
    
    data = {
        'complaint_id': [f"C{1000 + i}" for i in range(num_complaints)],
        'description': [f"{np.random.choice(config['categories'])} complaint at {np.random.choice(config['locations'])}" for _ in range(num_complaints)],
        'status': np.random.choice(['resolved', 'pending', 'rejected'], num_complaints, p=[0.6, 0.35, 0.05]),
        'priority': np.random.choice(['low', 'medium', 'high', 'critical'], num_complaints, p=[0.3, 0.4, 0.25, 0.05]),
        'dept_name': [dept_name] * num_complaints,
        'category': [np.random.choice(config['categories']) for _ in range(num_complaints)],
        'location': [np.random.choice(config['locations']) for _ in range(num_complaints)],
        'citizen_id': [f"CIT{np.random.randint(1000, 9999)}" for _ in range(num_complaints)]
    }
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=90)
    created_dates = [start_date + timedelta(days=np.random.randint(0, 90), hours=np.random.randint(0, 24), minutes=np.random.randint(0, 60)) for _ in range(num_complaints)]
    data['created_at'] = created_dates
    
    resolved_dates = []
    for i, status in enumerate(data['status']):
        if status == 'resolved':
            resolution_time = timedelta(days=np.random.randint(1, 30))
            resolved_dates.append(created_dates[i] + resolution_time)
        else:
            resolved_dates.append(pd.NaT)
    data['resolved_at'] = resolved_dates
    
    df = pd.DataFrame(data)
    df['created_at'] = pd.to_datetime(df['created_at'])
    df['resolved_at'] = pd.to_datetime(df['resolved_at'])
    df['resolution_days'] = (df['resolved_at'] - df['created_at']).dt.days
    df['age_days'] = (datetime.now() - df['created_at']).dt.days
    
    return df

@st.cache_data(ttl=300)
def load_complaints(dept_name):
    """Load complaints data - using synthetic data"""
    return generate_synthetic_data(dept_name)

# ---------------- UTILITY FUNCTIONS ----------------
def create_kpi_card(title, value, icon, color_class):
    return f"""
        <div class="kpi-card">
            <div class="kpi-icon">{icon}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-label">{title}</div>
        </div>
    """

def get_dept_color_palette(dept_name):
    colors = {
        "Municipality": ["#3498db", "#2ecc71", "#f39c12", "#e74c3c", "#9b59b6"],
        "PWD - Public Works": ["#e67e22", "#d35400", "#f39c12", "#f1c40f", "#e74c3c"],
        "Electricity Board": ["#f1c40f", "#f39c12", "#e67e22", "#3498db", "#2ecc71"],
        "Roadways Department": ["#2ecc71", "#27ae60", "#16a085", "#1abc9c", "#3498db"],
        "Railways": ["#9b59b6", "#8e44ad", "#3498db", "#2980b9", "#e74c3c"]
    }
    return colors.get(dept_name, ["#3498db", "#2ecc71", "#f39c12", "#e74c3c", "#9b59b6"])

def get_plotly_template():
    """Return Plotly template based on current theme"""
    if st.session_state.theme == 'dark':
        return 'plotly_dark'
    return 'plotly_white'

# ---------------- DASHBOARD COMPONENTS ----------------
def render_kpi_section(df):
    """Render KPI cards with animations"""
    total = len(df)
    resolved = len(df[df['status'] == 'resolved'])
    pending = len(df[df['status'] == 'pending'])
    rejected = len(df[df['status'] == 'rejected'])
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(create_kpi_card("Total Complaints", total, "📋", "kpi-total"), unsafe_allow_html=True)
    with col2:
        st.markdown(create_kpi_card("Resolved", resolved, "✅", "kpi-resolved"), unsafe_allow_html=True)
    with col3:
        st.markdown(create_kpi_card("Pending", pending, "⏳", "kpi-pending"), unsafe_allow_html=True)
    with col4:
        st.markdown(create_kpi_card("Rejected", rejected, "❌", "kpi-rejected"), unsafe_allow_html=True)
    
    if total > 0:
        resolution_rate = (resolved / total) * 100
        st.markdown("### 📈 Resolution Rate")
        st.progress(resolution_rate / 100)
        st.markdown(f"**{resolution_rate:.1f}%** of complaints resolved")

def create_analytics_tab(df, dept_name):
    """Create department-specific analytics"""
    colors = get_dept_color_palette(dept_name)
    template = get_plotly_template()
    
    col1, col2 = st.columns(2)
    
    with col1:
        if not df.empty:
            status_counts = df['status'].value_counts()
            fig_pie = px.pie(
                values=status_counts.values,
                names=status_counts.index,
                title="📊 Complaints by Status",
                color_discrete_sequence=colors,
                template=template
            )
            fig_pie.update_traces(textposition='inside', textinfo='percent+label')
            fig_pie.update_layout(showlegend=True, height=400, title_x=0.5, font=dict(size=12))
            st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        if not df.empty:
            priority_counts = df['priority'].value_counts()
            fig_bar = px.bar(
                x=priority_counts.index,
                y=priority_counts.values,
                title="🔥 Priority Distribution",
                color=priority_counts.values,
                color_continuous_scale="Viridis",
                template=template
            )
            fig_bar.update_layout(xaxis_title="Priority Level", yaxis_title="Number of Complaints", height=400, title_x=0.5)
            st.plotly_chart(fig_bar, use_container_width=True)
    
    if dept_name == "Municipality":
        render_municipality_analytics(df, colors, template)
    elif dept_name == "PWD - Public Works":
        render_pwd_analytics(df, colors, template)
    elif dept_name == "Electricity Board":
        render_electricity_analytics(df, colors, template)
    elif dept_name == "Roadways Department":
        render_roadways_analytics(df, colors, template)
    elif dept_name == "Railways":
        render_railways_analytics(df, colors, template)

def render_municipality_analytics(df, colors, template):
    """Municipality-specific analytics"""
    st.markdown("### 🏛️ Municipality Analytics")
    col1, col2 = st.columns(2)
    
    with col1:
        if 'category' in df.columns and not df.empty:
            category_counts = df['category'].value_counts().head(10)
            fig = px.bar(
                x=category_counts.values,
                y=category_counts.index,
                orientation='h',
                title="Top Complaint Categories",
                color=category_counts.values,
                color_continuous_scale="Blues",
                template=template
            )
            fig.update_layout(height=400, title_x=0.5)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if not df[df['status'] == 'resolved'].empty:
            avg_resolution = df[df['status'] == 'resolved']['resolution_days'].mean()
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=avg_resolution,
                title={'text': "Avg Resolution Time (Days)"},
                gauge={
                    'axis': {'range': [None, 30]},
                    'bar': {'color': colors[0]},
                    'steps': [
                        {'range': [0, 7], 'color': "lightgreen"},
                        {'range': [7, 14], 'color': "yellow"},
                        {'range': [14, 30], 'color': "red"}
                    ],
                    'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 21}
                }
            ))
            fig_gauge.update_layout(height=400, template=template)
            st.plotly_chart(fig_gauge, use_container_width=True)

def render_pwd_analytics(df, colors, template):
    """PWD-specific analytics"""
    st.markdown("### 🏗️ Public Works Analytics")
    col1, col2 = st.columns(2)
    
    with col1:
        if not df.empty:
            df['week'] = df['created_at'].dt.isocalendar().week
            weekly_counts = df.groupby('week').size()
            fig = px.line(x=weekly_counts.index, y=weekly_counts.values, title="Weekly Complaint Trends", markers=True, template=template)
            fig.update_traces(line_color=colors[0])
            fig.update_layout(height=400, title_x=0.5)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if not df.empty:
            aging_bins = pd.cut(df['age_days'], bins=[0, 7, 14, 30, 60, float('inf')], labels=['<7 days', '7-14 days', '14-30 days', '30-60 days', '>60 days'])
            aging_counts = aging_bins.value_counts()
            fig = px.bar(x=aging_counts.index, y=aging_counts.values, title="Complaint Aging Analysis", color=aging_counts.values, color_continuous_scale="Reds", template=template)
            fig.update_layout(height=400, title_x=0.5)
            st.plotly_chart(fig, use_container_width=True)

def render_electricity_analytics(df, colors, template):
    """Electricity Board-specific analytics"""
    st.markdown("### ⚡ Electricity Board Analytics")
    col1, col2 = st.columns(2)
    
    with col1:
        if not df[df['status'] == 'resolved'].empty:
            avg_downtime = df[df['status'] == 'resolved']['resolution_days'].mean()
            fig_metric = go.Figure()
            fig_metric.add_trace(go.Indicator(
                mode="number+gauge",
                value=avg_downtime * 24,
                title={'text': "Avg Resolution Time (Hours)"},
                number={'suffix': " hrs"},
                gauge={
                    'shape': "bullet",
                    'axis': {'range': [None, 72]},
                    'threshold': {'line': {'color': "red", 'width': 2}, 'thickness': 0.75, 'value': 48},
                    'steps': [{'range': [0, 24], 'color': "lightgreen"}, {'range': [24, 72], 'color': "yellow"}],
                    'bar': {'color': colors[0]}
                }
            ))
            fig_metric.update_layout(height=300, template=template)
            st.plotly_chart(fig_metric, use_container_width=True)
    
    with col2:
        if 'citizen_id' in df.columns and not df.empty:
            repeat_complaints = df.groupby('citizen_id').size()
            repeat_analysis = repeat_complaints.value_counts().head(5)
            fig = px.bar(x=repeat_analysis.index, y=repeat_analysis.values, title="Repeat Complaints Pattern", color=repeat_analysis.values, color_continuous_scale="Oranges", template=template)
            fig.update_layout(height=400, title_x=0.5)
            st.plotly_chart(fig, use_container_width=True)

def render_roadways_analytics(df, colors, template):
    """Roadways-specific analytics"""
    st.markdown("### 🛣️ Roadways Analytics")
    col1, col2 = st.columns(2)
    
    with col1:
        if 'location' in df.columns and not df.empty:
            location_counts = df['location'].value_counts().head(10)
            fig = px.bar(x=location_counts.values, y=location_counts.index, orientation='h', title="Top Complaint Areas", color=location_counts.values, color_continuous_scale="Greens", template=template)
            fig.update_layout(height=400, title_x=0.5)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        if not df.empty:
            df['response_time'] = np.random.normal(24, 8, len(df))
            fig = px.histogram(df, x='response_time', title="Response Time Distribution (Hours)", nbins=20, color_discrete_sequence=[colors[0]], template=template)
            fig.update_layout(height=400, title_x=0.5)
            st.plotly_chart(fig, use_container_width=True)

def render_railways_analytics(df, colors, template):
    """Railways-specific analytics"""
    st.markdown("### 🚂 Railways Analytics")
    col1, col2 = st.columns(2)
    
    with col1:
        if 'location' in df.columns and not df.empty:
            station_counts = df['location'].value_counts().head(5)
            fig = px.bar(x=station_counts.index, y=station_counts.values, title="Top 5 Stations with Most Complaints", color=station_counts.values, color_continuous_scale="Purples", template=template)
            fig.update_layout(height=400, title_x=0.5)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        satisfaction_data = {'Satisfied': 70, 'Neutral': 20, 'Dissatisfied': 10}
        fig = px.pie(values=list(satisfaction_data.values()), names=list(satisfaction_data.keys()), title="Customer Satisfaction Rate", color_discrete_sequence=colors, template=template)
        fig.update_layout(height=400, title_x=0.5)
        st.plotly_chart(fig, use_container_width=True)

def create_trends_tab(df):
    """Create trends analysis tab"""
    template = get_plotly_template()
    
    if df.empty:
        st.warning("No data available for trends analysis.")
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        daily_counts = df.groupby(df['created_at'].dt.date).size().reset_index()
        daily_counts.columns = ['date', 'count']
        fig_daily = px.line(daily_counts, x='date', y='count', title="📈 Daily Complaint Trends", markers=True, template=template)
        fig_daily.update_layout(height=400, title_x=0.5)
        st.plotly_chart(fig_daily, use_container_width=True)
    
    with col2:
        df['month'] = df['created_at'].dt.month_name()
        monthly_counts = df['month'].value_counts()
        fig_monthly = px.bar(x=monthly_counts.index, y=monthly_counts.values, title="📅 Monthly Distribution", color=monthly_counts.values, color_continuous_scale="Viridis", template=template)
        fig_monthly.update_layout(height=400, title_x=0.5)
        st.plotly_chart(fig_monthly, use_container_width=True)

def create_complaints_tab(df):
    """Create complaints list tab with filters and expandable details"""
    st.markdown("### 📋 Complaint Management")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        status_filter = st.selectbox("Filter by Status", ["All"] + list(df['status'].unique()))
    with col2:
        priority_filter = st.selectbox("Filter by Priority", ["All"] + list(df['priority'].unique()))
    with col3:
        if 'category' in df.columns:
            category_filter = st.selectbox("Filter by Category", ["All"] + list(df['category'].unique()))
        else:
            category_filter = "All"
    
    filtered_df = df.copy()
    if status_filter != "All":
        filtered_df = filtered_df[filtered_df['status'] == status_filter]
    if priority_filter != "All":
        filtered_df = filtered_df[filtered_df['priority'] == priority_filter]
    if category_filter != "All" and 'category' in df.columns:
        filtered_df = filtered_df[filtered_df['category'] == category_filter]
    
    st.markdown(f"**Showing {len(filtered_df)} complaints**")
    
    for idx, complaint in filtered_df.head(10).iterrows():
        with st.expander(f"🎫 Complaint #{complaint['complaint_id']} - {complaint['status'].title()}"):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**Description:** {complaint['description']}")
                st.markdown(f"**Priority:** {complaint['priority']}")
                st.markdown(f"**Created:** {complaint['created_at'].strftime('%Y-%m-%d %H:%M')}")
                if pd.notna(complaint['resolved_at']):
                    st.markdown(f"**Resolved:** {complaint['resolved_at'].strftime('%Y-%m-%d %H:%M')}")
            
            with col2:
                status_color = {'pending': '🟡', 'resolved': '🟢', 'rejected': '🔴'}.get(complaint['status'], '⚪')
                st.markdown(f"### {status_color} {complaint['status'].title()}")
                st.markdown(f"**Age:** {complaint['age_days']} days")
                if complaint['status'] == 'resolved' and pd.notna(complaint['resolution_days']):
                    st.markdown(f"**Resolution Time:** {complaint['resolution_days']} days")

# ---------------- MAIN DASHBOARD ----------------
def dashboard(dept_name):
    """Main dashboard function"""
    load_css()
    
    st.markdown(f'<div class="dashboard-header"><h1>📊 {dept_name} Analytics Portal</h1></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="dept-badge">{dept_name}</div>', unsafe_allow_html=True)
    
    with st.spinner("Loading dashboard data..."):
        complaints_df = load_complaints(dept_name)
    
    if complaints_df.empty:
        st.warning("⚠️ No complaints available for this department yet.")
        st.info("💡 Once complaints are submitted, you'll see comprehensive analytics here.")
        return
    
    render_kpi_section(complaints_df)
    
    tab1, tab2, tab3 = st.tabs(["📊 Analytics", "📈 Trends", "📋 Complaints"])
    
    with tab1:
        create_analytics_tab(complaints_df, dept_name)
    with tab2:
        create_trends_tab(complaints_df)
    with tab3:
        create_complaints_tab(complaints_df)

# ---------------- SIDEBAR FILTERS ----------------
def render_sidebar():
    """Render sidebar with filters and controls"""
    st.sidebar.markdown("## 🏛️ Department Portal")
    
    # Theme Toggle
    theme_icon = "🌙" if st.session_state.theme == 'light' else "☀️"
    theme_label = "Dark Mode" if st.session_state.theme == 'light' else "Light Mode"
    
    if st.sidebar.button(f"{theme_icon} {theme_label}", use_container_width=True):
        toggle_theme()
        st.rerun()
    
    st.sidebar.markdown("---")
    
    # Department selection
    departments = [
        "Municipality",
        "PWD - Public Works",
        "Electricity Board",
        "Roadways Department",
        "Railways"
    ]
    
    selected_dept = st.sidebar.selectbox(
        "🏢 Select Department",
        departments,
        help="Choose your department to view analytics"
    )
    
    # Date range filter
    st.sidebar.markdown("### 📅 Date Range")
    date_range = st.sidebar.date_input(
        "Select date range",
        value=[datetime.now() - timedelta(days=30), datetime.now()],
        help="Filter complaints by date range"
    )
    
    # Quick stats
    st.sidebar.markdown("### 📊 Quick Stats")
    if selected_dept:
        try:
            df = load_complaints(selected_dept)
            if not df.empty:
                st.sidebar.metric("📋 Total", len(df))
                st.sidebar.metric("✅ Resolved", len(df[df['status'] == 'resolved']))
                st.sidebar.metric("⏳ Pending", len(df[df['status'] == 'pending']))
        except:
            st.sidebar.warning("Unable to load stats")
    
    # Help section
    with st.sidebar.expander("ℹ️ Help & Info"):
        st.markdown("""
**How to use this dashboard:**

1. **Toggle Theme**: Switch between light and dark mode using the button above
2. **Select Department**: Choose your department from the dropdown
3. **View Analytics**: Explore charts and KPIs in the Analytics tab
4. **Check Trends**: Monitor complaint patterns over time
5. **Manage Complaints**: Review and track individual complaints

**Need help?** Contact IT support.
        """)
    
    return selected_dept

# ---------------- MAIN APP ----------------
def main():
    """Main application entry point"""
    selected_dept = render_sidebar()
    
    if selected_dept:
        dashboard(selected_dept)
    else:
        st.markdown("""
            <div class="welcome-container">
                <h1>🏛️ Welcome to Civic Analytics Portal</h1>
                <p>Please select a department from the sidebar to view analytics.</p>
            </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()