import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set a nice visual style
sns.set_theme(style="whitegrid")

def generate_chart_from_excel(file_path, question_column, chart_type='bar'):
    """
    Generates a chart from a specific column in an Excel sheet.
    
    :param file_path: Name of your Excel file (e.g., 'responses.xlsx')
    :param question_column: The exact header name of the column (The Question)
    :param chart_type: 'bar' or 'pie'
    """
    try:
        # 1. Load the Data
        # Google Forms usually puts headers in the first row
        df = pd.read_excel(file_path)
        
        # Check if column exists
        if question_column not in df.columns:
            print(f"Error: Column '{question_column}' not found. Available columns:")
            print(df.columns.tolist())
            return

        # 2. Process the Data
        # Count the frequency of each answer
        data_counts = df[question_column].value_counts()
        
        # 3. Create the Plot
        plt.figure(figsize=(10, 6)) # Set figure size
        
        if chart_type == 'bar':
            # Create a Bar Chart
            ax = sns.barplot(x=data_counts.index, y=data_counts.values, palette="viridis")
            plt.title(f"Results for: {question_column}", fontsize=14)
            plt.xlabel("Answers", fontsize=12)
            plt.ylabel("Count", fontsize=12)
            plt.xticks(rotation=45) # Rotate labels if they are long
            
            # Add numbers on top of bars
            for i in ax.containers:
                ax.bar_label(i,)

        elif chart_type == 'pie':
            # Create a Pie Chart
            plt.pie(data_counts, labels=data_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
            plt.title(f"Results for: {question_column}", fontsize=14)
            
        else:
            print("Invalid chart type. Please choose 'bar' or 'pie'.")
            return

        # 4. Show and Save
        plt.tight_layout() # Adjust layout to prevent clipping
        plt.savefig(f"{chart_type}_chart_output.png") # Save image
        print(f"Chart saved as {chart_type}_chart_output.png")
        plt.show()

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# --- USAGE EXAMPLE ---
# Replace 'responses.xlsx' with your actual file name
# Replace 'What is your favorite color?' with the EXACT question from your Google Form header
if __name__ == "__main__":
    
    excel_file = 'GED-411(Business Communication).xlsx' 
    
    # Example 1: Bar Chart for a multiple choice question
    question_1 = '1. I feel nervous when speaking in front of a group (Select only One).'
    generate_chart_from_excel(excel_file, question_1, chart_type='pie')

    # Example 2: Pie Chart for a Yes/No question
    # question_2 = 'Do you like coffee?'
    # generate_chart_from_excel(excel_file, question_2, chart_type='pie')