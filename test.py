import plotly.graph_objects as go

# Data from the provided cost breakdown
services = [
    "EC2 - Other", "Amazon EC2 - Compute", "Savings Plans", "Amazon RDS",
    "Amazon S3", "Amazon VPC", "Amazon ELB", "Amazon Security Hub",
    "Amazon Inspector", "Amazon CloudWatch"
]
costs = [
    1455.32, 841.16, 444.15, 423.71, 309.62, 194.13, 111.69, 105.39, 87.58, 58.29
]

# Create the bar chart
fig = go.Figure(data=[
    go.Bar(
        x=services,
        y=costs,
        text=[f"${cost:.2f}" for cost in costs],
        textposition='auto',
        marker_color='rgba(255, 153, 0, 0.7)'
    )
])

# Update layout for better readability
fig.update_layout(
    title='Top 10 AWS Services by Cost (July 9, 2025 - August 8, 2025)',
    xaxis_title='Services',
    yaxis_title='Cost ($)',
    xaxis_tickangle=-45,
    plot_bgcolor='rgba(240, 240, 240, 1)',
    paper_bgcolor='rgba(240, 240, 240, 1)',
    margin=dict(l=50, r=50, b=150, t=100, pad=4)
)

# Save the figure as a PNG file
fig.write_html("aws_cost_breakdown.html")
