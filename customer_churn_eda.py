"""
Customer Churn Analysis — Python EDA Script
=============================================
Tools   : pandas, matplotlib, seaborn
Dataset : Telco Customer Churn (7,043 customers)
Outputs : 10 charts saved to 4_python/charts/

Run:
    python customer_churn_eda.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

DATA_PATH  = '../1_data/Telco_Customer_Churn_Raw.csv'
CHARTS_DIR = 'charts'
os.makedirs(CHARTS_DIR, exist_ok=True)

NAVY  = '#1F3864'; BLUE  = '#2E75B6'; RED   = '#C00000'
AMBER = '#ED7D31'; GREEN = '#70AD47'; GRAY  = '#7F7F7F'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.titlesize': 13, 'axes.titleweight': 'bold',
    'axes.titlecolor': NAVY, 'figure.facecolor': 'white',
    'axes.facecolor': '#F8FAFE',
})

df = pd.read_csv(DATA_PATH)
df['ChurnBinary']  = (df['Churn'] == 'Yes').astype(int)
df['TenureBand']   = pd.cut(df['Tenure'], bins=[0,12,24,48,72], labels=['0-12 mo','13-24 mo','25-48 mo','49-72 mo'])
df['ChargesBand']  = pd.cut(df['MonthlyCharges'], bins=[0,35,65,85,120], labels=['<$35','$35-65','$65-85','>$85'])
avg_rate = df['ChurnBinary'].mean()
churn_yes = df[df['Churn']=='Yes']; churn_no = df[df['Churn']=='No']

print(f"Dataset loaded: {len(df):,} customers | Churn rate: {avg_rate:.1%}")
print("Generating 10 charts...\n")

def save(fig, name):
    fig.savefig(f'{CHARTS_DIR}/{name}', dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f"  ✓ {name}")

# Chart 1 — Churn Donut
fig,ax=plt.subplots(figsize=(5,4.5))
sizes=[df['ChurnBinary'].sum(),(df['Churn']=='No').sum()]
ax.pie(sizes,colors=[RED,GREEN],startangle=90,wedgeprops=dict(width=0.52),counterclock=False)
ax.text(0,0.08,f'{avg_rate:.1%}',ha='center',va='center',fontsize=22,fontweight='bold',color=RED)
ax.text(0,-0.18,'Churn\nRate',ha='center',va='center',fontsize=9,color=GRAY)
ax.legend(handles=[mpatches.Patch(color=RED,label=f'Churned ({sizes[0]:,})'),
                   mpatches.Patch(color=GREEN,label=f'Retained ({sizes[1]:,})')],
          loc='lower center',ncol=2,fontsize=9,frameon=False)
ax.set_title('Overall Churn Split',fontsize=13,fontweight='bold',color=NAVY,pad=10)
plt.tight_layout(); save(fig,'01_churn_donut.png')

# Chart 2 — By Contract
con=df.groupby('Contract')['ChurnBinary'].agg(['mean','sum','count']).reset_index()
con.columns=['Contract','Rate','Churned','Total']; con=con.sort_values('Rate',ascending=True)
fig,ax=plt.subplots(figsize=(7,4))
bars=ax.barh(con['Contract'],con['Rate']*100,color=[RED if r>avg_rate*1.2 else BLUE for r in con['Rate']],height=0.5,edgecolor='white')
for bar,(_,row) in zip(bars,con.iterrows()):
    ax.text(bar.get_width()+0.3,bar.get_y()+bar.get_height()/2,f"{row['Rate']:.1%}  ({int(row['Churned'])})",va='center',fontsize=10,fontweight='bold',color=NAVY)
ax.axvline(avg_rate*100,color=AMBER,linestyle='--',linewidth=1.5,label=f'Avg {avg_rate:.1%}')
ax.set_xlabel('Churn Rate (%)'); ax.set_xlim(0,55); ax.legend(fontsize=9)
ax.set_title('Churn Rate by Contract Type\n(Month-to-month = highest risk)',fontsize=12,fontweight='bold',color=NAVY)
plt.tight_layout(); save(fig,'02_churn_by_contract.png')

# Chart 3 — By Internet Service
inet=df.groupby('InternetService')['ChurnBinary'].agg(['mean','sum','count']).reset_index()
inet.columns=['Service','Rate','Churned','Total']; inet=inet.sort_values('Rate',ascending=True)
fig,ax=plt.subplots(figsize=(7,4))
bars=ax.barh(inet['Service'],inet['Rate']*100,color=[RED if r>avg_rate*1.2 else AMBER if r>avg_rate else GREEN for r in inet['Rate']],height=0.5,edgecolor='white')
for bar,(_,row) in zip(bars,inet.iterrows()):
    ax.text(bar.get_width()+0.3,bar.get_y()+bar.get_height()/2,f"{row['Rate']:.1%}  ({int(row['Churned'])})",va='center',fontsize=10,fontweight='bold',color=NAVY)
ax.axvline(avg_rate*100,color=NAVY,linestyle='--',linewidth=1.5,label=f'Avg {avg_rate:.1%}')
ax.set_xlabel('Churn Rate (%)'); ax.set_xlim(0,50); ax.legend(fontsize=9)
ax.set_title('Churn Rate by Internet Service\n(Fiber optic users churn most)',fontsize=12,fontweight='bold',color=NAVY)
plt.tight_layout(); save(fig,'03_churn_by_internet.png')

# Chart 4 — Tenure Distribution
fig,ax=plt.subplots(figsize=(9,5))
bins=np.arange(0,75,3)
ax.hist(churn_no['Tenure'],bins=bins,alpha=0.7,color=BLUE,label='Retained',edgecolor='white')
ax.hist(churn_yes['Tenure'],bins=bins,alpha=0.8,color=RED,label='Churned',edgecolor='white')
ax.axvline(churn_no['Tenure'].mean(),color=BLUE,linestyle='--',linewidth=1.5,label=f"Retained avg {churn_no['Tenure'].mean():.1f} mo")
ax.axvline(churn_yes['Tenure'].mean(),color=RED,linestyle='--',linewidth=1.5,label=f"Churned avg {churn_yes['Tenure'].mean():.1f} mo")
ax.set_xlabel('Tenure (Months)'); ax.set_ylabel('Customers')
ax.set_title('Tenure Distribution — Churned vs Retained\n(Churned customers leave early)',fontsize=12,fontweight='bold',color=NAVY)
ax.legend(fontsize=9); plt.tight_layout(); save(fig,'04_tenure_distribution.png')

# Chart 5 — Monthly Charges
fig,ax=plt.subplots(figsize=(9,5))
bins2=np.linspace(df['MonthlyCharges'].min(),df['MonthlyCharges'].max(),30)
ax.hist(churn_no['MonthlyCharges'],bins=bins2,alpha=0.7,color=BLUE,label='Retained',edgecolor='white')
ax.hist(churn_yes['MonthlyCharges'],bins=bins2,alpha=0.8,color=RED,label='Churned',edgecolor='white')
ax.axvline(churn_no['MonthlyCharges'].mean(),color=BLUE,linestyle='--',linewidth=1.5,label=f"Retained avg ${churn_no['MonthlyCharges'].mean():.1f}")
ax.axvline(churn_yes['MonthlyCharges'].mean(),color=RED,linestyle='--',linewidth=1.5,label=f"Churned avg ${churn_yes['MonthlyCharges'].mean():.1f}")
ax.set_xlabel('Monthly Charges ($)'); ax.set_ylabel('Customers')
ax.set_title('Monthly Charges — Churned vs Retained\n(Higher charges → more churn)',fontsize=12,fontweight='bold',color=NAVY)
ax.legend(fontsize=9); plt.tight_layout(); save(fig,'05_monthly_charges.png')

# Chart 6 — Heatmap: Contract × Internet
pivot=df.groupby(['Contract','InternetService'])['ChurnBinary'].mean().unstack()
fig,ax=plt.subplots(figsize=(8,5))
sns.heatmap(pivot*100,annot=True,fmt='.1f',cmap='YlOrRd',linewidths=0.5,linecolor='white',ax=ax,cbar_kws={'label':'Churn Rate (%)'})
ax.set_xlabel('Internet Service',fontweight='bold'); ax.set_ylabel('Contract Type',fontweight='bold')
ax.set_title('Churn Heatmap: Contract Type × Internet Service (%)',fontsize=12,fontweight='bold',color=NAVY)
plt.tight_layout(); save(fig,'06_contract_internet_heatmap.png')

# Chart 7 — Tenure Band
tb=df.groupby('TenureBand',observed=True)['ChurnBinary'].agg(['mean','count']).reset_index()
tb.columns=['Tenure','Rate','Count']
fig,ax=plt.subplots(figsize=(7,4.5))
bars=ax.bar(tb['Tenure'],tb['Rate']*100,color=[RED if r>avg_rate*1.3 else AMBER if r>avg_rate else GREEN for r in tb['Rate']],width=0.5,edgecolor='white')
for bar,(_,row) in zip(bars,tb.iterrows()):
    ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+0.4,f"{row['Rate']:.1%}\nn={int(row['Count'])}",ha='center',fontsize=9.5,fontweight='bold',color=NAVY)
ax.axhline(avg_rate*100,color=AMBER,linestyle='--',linewidth=1.5,label=f'Avg {avg_rate:.1%}')
ax.set_xlabel('Tenure Band'); ax.set_ylabel('Churn Rate (%)')
ax.set_title('Churn Rate by Tenure Band\n(New customers 0-12 mo = highest risk)',fontsize=12,fontweight='bold',color=NAVY)
ax.legend(); ax.set_ylim(0,60); plt.tight_layout(); save(fig,'07_churn_by_tenure.png')

# Chart 8 — Correlation
num_cols=['ChurnBinary','Tenure','MonthlyCharges','TotalCharges','SeniorCitizen']
corr=df[num_cols].corr()
labels=['Churn','Tenure','Monthly $','Total $','Senior']
fig,ax=plt.subplots(figsize=(7,5.5))
mask=np.triu(np.ones_like(corr,dtype=bool))
sns.heatmap(corr,mask=mask,annot=True,fmt='.2f',cmap='coolwarm',center=0,linewidths=0.5,linecolor='white',ax=ax,vmin=-0.6,vmax=0.6)
ax.set_xticklabels(labels,rotation=45,ha='right',fontsize=10); ax.set_yticklabels(labels,rotation=0,fontsize=10)
ax.set_title('Correlation Matrix — Key Variables\n(Tenure = strongest negative predictor)',fontsize=11,fontweight='bold',color=NAVY)
plt.tight_layout(); save(fig,'08_correlation_matrix.png')

# Chart 9 — Risk Factors
risk_map={
    'Month-to-month':    df[df['Contract']=='Month-to-month']['ChurnBinary'].mean()*100,
    'Fiber optic':       df[df['InternetService']=='Fiber optic']['ChurnBinary'].mean()*100,
    'Tenure < 12 mo':    df[df['Tenure']<12]['ChurnBinary'].mean()*100,
    'Electronic check':  df[df['PaymentMethod']=='Electronic check']['ChurnBinary'].mean()*100,
    'Senior Citizen':    df[df['SeniorCitizen']==1]['ChurnBinary'].mean()*100,
    'No Online Security':df[df['OnlineSecurity']=='No']['ChurnBinary'].mean()*100,
    'No Tech Support':   df[df['TechSupport']=='No']['ChurnBinary'].mean()*100,
    'No Partner':        df[df['Partner']=='No']['ChurnBinary'].mean()*100,
    'Paperless Billing': df[df['PaperlessBilling']=='Yes']['ChurnBinary'].mean()*100,
    'Monthly > $65':     df[df['MonthlyCharges']>65]['ChurnBinary'].mean()*100,
}
sp=sorted(zip(risk_map.values(),risk_map.keys())); rates_s,factors_s=zip(*sp)
fig,ax=plt.subplots(figsize=(9,6))
bar_colors=[RED if r>avg_rate*100*1.3 else AMBER if r>avg_rate*100 else BLUE for r in rates_s]
bars=ax.barh(factors_s,rates_s,color=bar_colors,height=0.55,edgecolor='white')
ax.axvline(avg_rate*100,color=NAVY,linestyle='--',linewidth=1.5,label=f'Avg {avg_rate:.1%}')
for bar in bars: ax.text(bar.get_width()+0.3,bar.get_y()+bar.get_height()/2,f'{bar.get_width():.1f}%',va='center',fontsize=9.5,fontweight='bold')
ax.set_xlabel('Churn Rate (%)'); ax.set_xlim(0,55)
ax.set_title('Churn Rate by Key Risk Factors',fontsize=13,fontweight='bold',color=NAVY)
ax.legend(handles=[mpatches.Patch(color=RED,label='High risk'),mpatches.Patch(color=AMBER,label='Medium risk'),mpatches.Patch(color=BLUE,label='Below avg')],fontsize=9,loc='lower right')
plt.tight_layout(); save(fig,'09_risk_factors.png')

# Chart 10 — Payment Method
pay=df.groupby('PaymentMethod')['ChurnBinary'].agg(['mean','count']).reset_index()
pay.columns=['Method','Rate','Count']; pay=pay.sort_values('Rate',ascending=True)
fig,ax=plt.subplots(figsize=(8,4.5))
bars=ax.barh(pay['Method'],pay['Rate']*100,color=[RED if r>avg_rate*1.2 else BLUE for r in pay['Rate']],height=0.5,edgecolor='white')
for bar,(_,row) in zip(bars,pay.iterrows()):
    ax.text(bar.get_width()+0.3,bar.get_y()+bar.get_height()/2,f"{row['Rate']:.1%}",va='center',fontsize=10,fontweight='bold',color=NAVY)
ax.axvline(avg_rate*100,color=AMBER,linestyle='--',linewidth=1.5,label=f'Avg {avg_rate:.1%}')
ax.set_xlabel('Churn Rate (%)'); ax.set_xlim(0,45); ax.legend(fontsize=9)
ax.set_title('Churn Rate by Payment Method\n(Electronic check = highest risk)',fontsize=12,fontweight='bold',color=NAVY)
plt.tight_layout(); save(fig,'10_churn_by_payment.png')

print(f"\n✅  All 10 charts saved to ./{CHARTS_DIR}/")
print("\n── Key Stats ─────────────────────────────────────────")
print(f"  Overall churn rate        : {avg_rate:.1%}")
print(f"  Month-to-month churn      : {df[df.Contract=='Month-to-month'].ChurnBinary.mean():.1%}")
print(f"  Fiber optic churn         : {df[df.InternetService=='Fiber optic'].ChurnBinary.mean():.1%}")
print(f"  Avg tenure (churned)      : {churn_yes.Tenure.mean():.1f} months")
print(f"  Avg tenure (retained)     : {churn_no.Tenure.mean():.1f} months")
print(f"  Avg charges (churned)     : ${churn_yes.MonthlyCharges.mean():.2f}")
print(f"  Avg charges (retained)    : ${churn_no.MonthlyCharges.mean():.2f}")
