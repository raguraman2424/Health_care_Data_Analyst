import pandas as pd  
import matplotlib.pyplot as plt
import seaborn as sns
# load the dataset from csv file
health_data = pd.read_csv("health_dataset.csv")
print(health_data.head(5))
print(health_data.tail(5))
# Total No Of Count In Given Dataset

data=health_data['Patient ID'].value_counts().count()
print("Total No Of patient Occured In Given Dataset:",data)

data1=health_data['Gender'].value_counts().count()
print("Total No Of Gender Occured In Given Dataset:",data1)

data2=health_data['Disease'].value_counts().count()
print("Total No Of Diseases Occured In Given Dataset:",data2)

data3=health_data['Treatment'].value_counts().count()
print("Total No Of Treatment Occured In Given Dataset:",data3)


# count of total patients
total_records = health_data.shape[0]
print("Total Patients :",total_records)
# population distribution using gender
gender_count = health_data['Gender'].value_counts()
print("Gender Distribution :")
print(gender_count)

# visualize gender_count
plt.figure(figsize=(8,5))
ax =gender_count.plot(kind='bar',color=['skyblue','lightgreen'])
plt.title("Total Patients by Gender")
plt.xlabel("Types Of Gender")
plt.ylabel("NO Of Patients")

# label part
for bar in ax.patches:
    height = bar.get_height()
    ax.annotate(
        int(height),
        xy = (bar.get_x() + bar.get_width()/2,height),
        xytext =(0,2),
        textcoords = "offset points",
        ha = "center",
        va = "bottom"
    )
plt.show()

# age group by total visit

# convert admission date and birth date in proper date format

health_data['Admission Date'] = pd.to_datetime(health_data['Admission Date'])
health_data['Date of Birth'] = pd.to_datetime(health_data['Date of Birth'])

# calculate the patient age of admission in year
age_timedelta = health_data['Age'] = (health_data['Admission Date']- health_data['Date of Birth'])
health_data['Age'] = age_timedelta.dt.days / 365.25
health_data['Age'] = health_data['Age'].astype(int)
print(health_data["Age"])

# define age bins
bins = [0,20,40,60,80,100]
labels = ['0-20','21-40','41-60','61-80','81-100']

# create age group using bis
health_data["Age_Group"] = pd.cut(health_data["Age"],bins=bins,labels=labels,right=False)
print(health_data["Age_Group"])

# count the no of patients in each age group

age_count = health_data["Age_Group"].value_counts()
print(age_count)

# visualize age group

plt.figure(figsize=(8,5))
age_count.plot(kind='bar',color='orange')
plt.xticks(rotation=45)
plt.title("Patient Age Difference")
plt.xlabel("Age Difference")
plt.ylabel("No of Age")
print(age_count)
plt.show()


# disease most commanly diagnosed among the patient

disease_count = health_data['Disease'].value_counts()
print(disease_count)

total_count_disease = disease_count.sum()
format_value = "{:,}".format(total_count_disease)
print("Total No.Of Diseases from given Dataset :",format_value)

# visualize using disease 
plt.figure(figsize=(8,5))
disease_count.plot(kind='bar',color='brown')
plt.xticks(rotation=45)
plt.title("Diseases By Count")
plt.xlabel("Diseases Name")
plt.ylabel("No of diseases")
plt.show()

# people where caused by more disease

disease_count=health_data['Disease'].value_counts().nlargest(5)
print(disease_count)

total_value = disease_count.sum()
format_value = "{:,}".format(total_value)
print("Total  No.Of Diseases from nlargest :",format_value)

# visualize using plot
plt.figure(figsize=(8,5))
disease_count.plot(kind='bar',color='yellow')
plt.xticks(rotation=45)
plt.title("Diseases By Count")
plt.xlabel("Diseases Name")
plt.ylabel("No of Diseases")
plt.show()

disease_count=health_data['Disease'].value_counts().nsmallest(5)
print(disease_count)

total_value1 = disease_count.sum()
format_value1 = "{:,}".format(total_value1)
print("Total  No.Of Diseases from nlargest :",format_value1)

# visualize using plot
plt.figure(figsize=(8,5))
disease_count.plot(kind='bar',color='green')
plt.xticks(rotation=45)
plt.title("Diseases By Count")
plt.xlabel("Diseases Name")
plt.ylabel("No of Diseases ")
plt.show()

disease_count_top_value = health_data['Disease'].value_counts()
total_count_disease = health_data['Disease'].value_counts().sum()
print("disease_count_top_value :",disease_count_top_value)
print("total_count_disease :",total_count_disease)

percentage = (disease_count_top_value/total_count_disease)*100
round_off = percentage.round(0).astype(int)

for disease,pct in round_off.items():
    print(f"{disease}: {pct}%")

#  certain disease more prevalent in one gender compare to another

Gender_disease = pd.crosstab(health_data['Disease'],health_data['Gender'])
print("Disease that are common in genders:")
print(Gender_disease)

# convert date in porper data type

health_data['Admission Date'] = pd.to_datetime(health_data['Admission Date'])
health_data['Discharge Date'] = pd.to_datetime(health_data['Discharge Date'])
health_data['Stay Date'] = (health_data['Discharge Date']-health_data['Admission Date']).dt.days
# print(health_data[['Stay Date','Admission Date','Discharge Date']])

# visualize using plot

labels = ['Admission Date','Discharge Date','Stay Date']
colors = ['red','blue','yellow']
sizes = [50, 30, 20] 

plt.figure(figsize=(8,5))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors,
        startangle=140, wedgeprops={'edgecolor':'white','linewidth':2})
plt.gca().add_artist(plt.Circle((0,0),0.70,fc='white'))
plt.show()



# group stay duration 

bins = [-1,0,3,7,14,float('inf')]
labels = ['Same Day',"1-3 Days","4-7 Days","8-14 Days","Above 21 Days"]
health_data['Stay Duration'] = pd.cut(health_data['Stay Date'],bins = bins, labels=labels,right=True)
print(health_data["Stay Date"])

# Count number of patients per stay duration
Total_Group_Patient = health_data['Stay Date'].value_counts()

print("Patients grouped by Stay Duration:")
print(Total_Group_Patient)

# visualization
plt.figure(figsize=(8,5))
Total_Group_Patient.plot(kind='bar', color='green')
plt.xticks(rotation=45)
plt.title("Days vs Number of Patients")
plt.xlabel("Duration (Days)")
plt.ylabel("Number of Patients")
plt.show()


# filter the records where the cause of death is not empty

death_cause = health_data.dropna(subset="Cause of Death")
count_cause = death_cause['Cause of Death'].value_counts()
print(count_cause)

# visualize using plot
plt.figure(figsize=(8,5))
count_cause.plot(kind='bar',color='gray')
plt.xticks(rotation=45)
plt.title("Cause of Death")
plt.xlabel("No of Causes")
plt.ylabel("No of Causes")
plt.show()

# total deceased patientents

total_patients = health_data.shape[0]
total_death = (health_data['Treatment Status'].str.lower()=='deceased').sum()

# percentage of deceased

death_rate = (total_death/total_patients)*100 if total_patients>0 else 0

print("Total Patient :",total_patients)
print("Total Death :",total_death)
print("Death Rate :",death_rate)

# total recovered patients
total_death = (health_data['Treatment Status'].str.lower()=='recovered').sum()
recovered_rate = (total_death/total_patients)*100 if total_patients>0 else 0

print("Recovered Rate :",recovered_rate)

# under treatement

under_treatment = 100-(recovered_rate+death_rate)
print("Under_Treatment :",under_treatment)

# visualize using plot
labels = ['Recovered','Deceased','Under_Treatment']
sizes = [recovered_rate,death_rate,under_treatment]
colors = ['red','green','blue']
plt.figure(figsize=(8,5))
plt.pie(sizes,labels=labels,autopct='%1.1f%%',colors=colors,startangle=140,wedgeprops={'edgecolor':'white','linewidth':2})
plt.gca().add_artist(plt.Circle((0,0),0.70,fc='white'))
plt.show()


# converst admission date to proper date format

health_data['Admission Date'] = pd.to_datetime(health_data['Admission Date'],errors='coerce')

# extract the short day and month name

health_data['Admission Month'] = health_data['Admission Date'].dt.strftime('%b')
health_data['Admission Day'] = health_data['Admission Date'].dt.strftime('%a')

# define proper order for month 

month_order = [
    'Jan','Feb','May','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'
]

day_order = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']

# create pivot table

admission_heatmap = health_data.pivot_table(
    index = 'Admission Day',
    columns='Admission Month',
    aggfunc='size',
    fill_value=0

)

# correct re order of heatmap data

admission_heatmap_sorted = admission_heatmap.reindex(index = day_order,columns = month_order)
print("Admission_Heatmap_Sorted :", admission_heatmap_sorted)

# visualize using plot heatmap

plt.figure(figsize=(8,5))
sns.heatmap(admission_heatmap_sorted,annot=True,fmt="d",cmap="viridis")
plt.title("Total Patient by week on a monthly bases")
plt.show()

# create a new  column
health_data['Admission Day'] = health_data['Admission Date'].dt.strftime('%a')

# group data by day name and count admission

admission_day = health_data.groupby("Admission Day").size()

# sort the name of day

day_order = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
admission_day = admission_day.reindex(day_order,fill_value=0)

# create a visual using plot

admission_day.plot(kind='bar',color="orange",figsize=(8,5))
plt.title("Admission by Day of week")
plt.show()

# filter using year of admission

selected_year = 2023
h_year = health_data[health_data['Admission Date'].dt.year == selected_year].copy()

# adding month column

h_year['Admission Month'] = h_year['Admission Date'].dt.month

# month name 
 
h_year['Month Name'] = h_year['Admission Date'].dt.month_name()

# total admission on monthly basis

monthly_admission = (
    h_year
    .groupby(['Admission Month','Month Name'])
    .size()
    .reset_index(name = 'Total Patients')
    .sort_values('Admission Month')
)

# visualize using plot

plt.figure(figsize=(8,5))

plt.plot(monthly_admission['Month Name'],monthly_admission['Total Patients'],
        marker='1',
        linestyle = '-',
        color='brown'
)
plt.title("Total Patient Admitted In The Year",fontsize=20,color = 'green')
plt.xticks(rotation=45)
plt.show()
