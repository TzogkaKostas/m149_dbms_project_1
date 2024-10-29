victic_age: int because there is an entry with 3 characters (120)
df.loc[df['Status Desc'] == 'UNK', ['Status']] = 'CC': needed because
crime: concat verically all crime codes and drop duplicates.
        dropping duplicates is needed for keeping only the crime codes that 
        contain a non-empty description.
crime and mocode: many-to-many relation
