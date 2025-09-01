import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, ConnectionPatch
import numpy as np

def create_pipeline_flowchart():
    """Create a visual flow chart of the tweet analysis pipeline"""
    
    # Create figure and axis
    fig, ax = plt.subplots(1, 1, figsize=(16, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis('off')
    
    # Define colors
    colors = {
        'data_input': '#E8F4FD',
        'preprocessing': '#FFF2CC',
        'analysis': '#D5E8D4',
        'clustering': '#E1D5E7',
        'output': '#F8CECC'
    }
    
    # Define box properties
    box_props = {
        'boxstyle': 'round,pad=0.5',
        'facecolor': 'white',
        'edgecolor': 'black',
        'linewidth': 2
    }
    
    # 1. Data Input
    data_input = FancyBboxPatch((0.5, 10.5), 2, 0.8, **box_props)
    data_input.set_facecolor(colors['data_input'])
    ax.add_patch(data_input)
    ax.text(1.5, 10.9, 'Tweet Dataset\n(tweet_master_dataset.csv)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 2. Category Selection
    category_select = FancyBboxPatch((3.5, 10.5), 2, 0.8, **box_props)
    category_select.set_facecolor(colors['data_input'])
    ax.add_patch(category_select)
    ax.text(4.5, 10.9, 'Category Selection\n(food, education, etc.)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 3. Data Preprocessing
    preprocessing = FancyBboxPatch((6.5, 10.5), 2, 0.8, **box_props)
    preprocessing.set_facecolor(colors['preprocessing'])
    ax.add_patch(preprocessing)
    ax.text(7.5, 10.9, 'Data Preprocessing\n(Load & Filter)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 4. Hashtag Extraction
    hashtag_extract = FancyBboxPatch((1.5, 9), 2, 0.8, **box_props)
    hashtag_extract.set_facecolor(colors['preprocessing'])
    ax.add_patch(hashtag_extract)
    ax.text(2.5, 9.4, 'Hashtag Extraction\n(extract_hashtags)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 5. TF-IDF Vectorization
    tfidf = FancyBboxPatch((4.5, 9), 2, 0.8, **box_props)
    tfidf.set_facecolor(colors['preprocessing'])
    ax.add_patch(tfidf)
    ax.text(5.5, 9.4, 'TF-IDF Vectorization\n(TfidfVectorizer)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 6. K-Means Clustering
    clustering = FancyBboxPatch((7.5, 9), 2, 0.8, **box_props)
    clustering.set_facecolor(colors['clustering'])
    ax.add_patch(clustering)
    ax.text(8.5, 9.4, 'K-Means Clustering\n(6 clusters)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 7. Cluster Formation
    cluster_form = FancyBboxPatch((2.5, 7.5), 2, 0.8, **box_props)
    cluster_form.set_facecolor(colors['clustering'])
    ax.add_patch(cluster_form)
    ax.text(3.5, 7.9, 'Cluster Formation\n(Group tweets)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 8. Hashtag Analysis
    hashtag_analysis = FancyBboxPatch((5.5, 7.5), 2, 0.8, **box_props)
    hashtag_analysis.set_facecolor(colors['analysis'])
    ax.add_patch(hashtag_analysis)
    ax.text(6.5, 7.9, 'Hashtag Analysis\n(Top hashtags per cluster)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 9. Sentiment Analysis
    sentiment = FancyBboxPatch((1, 6), 2, 0.8, **box_props)
    sentiment.set_facecolor(colors['analysis'])
    ax.add_patch(sentiment)
    ax.text(2, 6.4, 'Sentiment Analysis\n(analyze_sentiment)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 10. Bot Detection
    bot_detect = FancyBboxPatch((3.5, 6), 2, 0.8, **box_props)
    bot_detect.set_facecolor(colors['analysis'])
    ax.add_patch(bot_detect)
    ax.text(4.5, 6.4, 'Bot Detection\n(bot_detection)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 11. Misinformation Detection
    misinfo = FancyBboxPatch((6, 6), 2, 0.8, **box_props)
    misinfo.set_facecolor(colors['analysis'])
    ax.add_patch(misinfo)
    ax.text(7, 6.4, 'Misinformation Detection\n(misinformation_detection)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 12. Results Aggregation
    results = FancyBboxPatch((2.5, 4.5), 2, 0.8, **box_props)
    results.set_facecolor(colors['output'])
    ax.add_patch(results)
    ax.text(3.5, 4.9, 'Results Aggregation\n(Count statistics)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 13. API Response
    api_response = FancyBboxPatch((5.5, 4.5), 2, 0.8, **box_props)
    api_response.set_facecolor(colors['output'])
    ax.add_patch(api_response)
    ax.text(6.5, 4.9, 'API Response\n(JSON output)', 
            ha='center', va='center', fontsize=10, fontweight='bold')
    
    # Add arrows (connections)
    arrows = [
        # Main flow
        ((1.5, 10.5), (4.5, 10.5)),  # Data to Category
        ((4.5, 10.5), (7.5, 10.5)),  # Category to Preprocessing
        ((7.5, 10.5), (2.5, 9)),     # Preprocessing to Hashtag
        ((2.5, 9), (5.5, 9)),        # Hashtag to TF-IDF
        ((5.5, 9), (8.5, 9)),        # TF-IDF to Clustering
        ((8.5, 9), (3.5, 7.5)),      # Clustering to Cluster Formation
        ((3.5, 7.5), (6.5, 7.5)),    # Cluster Formation to Hashtag Analysis
        ((6.5, 7.5), (2, 6)),        # Hashtag Analysis to Sentiment
        ((6.5, 7.5), (4.5, 6)),      # Hashtag Analysis to Bot Detection
        ((6.5, 7.5), (7, 6)),        # Hashtag Analysis to Misinfo
        ((2, 6), (3.5, 4.5)),        # Sentiment to Results
        ((4.5, 6), (3.5, 4.5)),      # Bot Detection to Results
        ((7, 6), (3.5, 4.5)),        # Misinfo to Results
        ((3.5, 4.5), (6.5, 4.5)),    # Results to API Response
    ]
    
    for start, end in arrows:
        arrow = ConnectionPatch(start, end, "data", "data",
                              arrowstyle="->", shrinkA=5, shrinkB=5,
                              mutation_scale=20, fc="black", ec="black")
        ax.add_patch(arrow)
    
    # Add title
    ax.text(5, 11.5, 'Tweet Analysis Pipeline Flow Chart', 
            ha='center', va='center', fontsize=16, fontweight='bold')
    
    # Add legend
    legend_elements = [
        patches.Patch(color=colors['data_input'], label='Data Input'),
        patches.Patch(color=colors['preprocessing'], label='Preprocessing'),
        patches.Patch(color=colors['clustering'], label='Clustering'),
        patches.Patch(color=colors['analysis'], label='Analysis'),
        patches.Patch(color=colors['output'], label='Output')
    ]
    ax.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(0, 0.3))
    
    plt.tight_layout()
    plt.savefig('pipeline_flowchart.png', dpi=300, bbox_inches='tight')
    print("Flow chart saved as 'pipeline_flowchart.png'")
    
    # Try to show the plot, but don't fail if display is not available
    try:
        plt.show()
    except Exception as e:
        print(f"Could not display plot: {e}")
        print("The flow chart has been saved as 'pipeline_flowchart.png'")
    
    return fig

if __name__ == "__main__":
    try:
        create_pipeline_flowchart()
        print("Pipeline flow chart generated successfully!")
    except Exception as e:
        print(f"Error generating flow chart: {e}")
