print('Hello World')


import pandas as pd


def structureData():

    # put batch of data into string, every line of text is depicted by '\n'
    first_data_batch = 'Center/Daycare\n825 23rd Street South\nArlington, VA 22202\n703-979-BABY (2229)\n22.\nMaria Teresa Desaba, Owner/Director; Tony Saba, Org. Director.\nWebsite: www.mariateresasbabies.com\nServing children 6 wks to 5yrs full-time.'
    second_data_batch = 'National Science Foundation Child Development Center\n23.\n4201 Wilson Blvd., Suite 180 22203\n703-292-4794\nWebsite: www.brighthorizons.com 112 children, ages 6 wks - 5 yrs.\n7:00 a.m. – 6:00 p.m. Summer Camp for children 5 - 9 years.'

    # split data into array by '\n'
    first_data_batch = first_data_batch.split('\n')
    second_data_batch = second_data_batch.split('\n')

    # iterate through each element in the first array 
    # and manually put that element into correct position of the data dictionary
    # which later on is going to become an excel table (csv file)

    structured_dict = {
        'id': [],
        'Company Name': [[] for batch in range(2)],
        'Street Address': [[] for batch in range(2)],
        'City/State/ZIP': [[] for batch in range(2)],
        'Phone': [[] for batch in range(2)],
        'Owner/Director': [[] for batch in range(2)],
        'Org. Director': [[] for batch in range(2)],
        'Website': [[] for batch in range(2)],
        'Working Hours': [[] for batch in range(2)],
        'Additional Information': [[] for batch in range(2)]}

    # iterating over the first batch of data
    for idx, element in enumerate(first_data_batch):

        if idx == 0:
            structured_dict['Company Name'][0].append(element)
            continue

        elif idx == 1:
            structured_dict['Street Address'][0].append(element)
            continue

        elif idx == 2:
            element = element.replace(',', '').replace(' ', '/')
            structured_dict['City/State/ZIP'][0].append(element)
            continue

        elif idx == 3:
            element = element.replace('BABY (2229)', '2229')
            structured_dict['Phone'][0].append(element)
            continue

        elif idx == 4:
            element = element.replace('.', '')
            structured_dict['id'].append(element)
            continue

        elif idx == 5:
            element = element.split(';')
            dir = element[0].split(',')[0]
            org_dir = element[1].split(',')[0]

            structured_dict['Owner/Director'][0].append(dir) 
            structured_dict['Org. Director'][0].append(org_dir) 
            continue

        elif idx == 6:
            element = element.split(' ')[1]
            structured_dict['Website'][0].append(element)
            continue
        
        elif idx == 7:
            structured_dict['Additional Information'][0].append(element)
    
    # iterating over the second batch of data
    for idx, element in enumerate(second_data_batch):

        if idx == 0:
            structured_dict['Company Name'][1].append(element)
            continue

        elif idx == 1:
            element = element.replace('.', '')
            structured_dict['id'].append(element)
            continue

        elif idx == 2:
            structured_dict['Street Address'][1].append(element)
            continue

        elif idx == 3:
            structured_dict['Phone'][1].append(element)
            continue

        elif idx == 4:
            split_element = element.split(' ')
            website = split_element[1]
            add_info = split_element[2:]
            add_info = ' '.join(add_info)

            structured_dict['Website'][1].append(website)
            structured_dict['Additional Information'][1].append(add_info)
            continue

        elif idx == 5:
            element = element.split(' ')
            time = element[0:5]
            time = ' '.join(time)
            add_info = element[5:]
            add_info = ' '.join(add_info)

            structured_dict['Working Hours'][1].append(time)
            structured_dict['Additional Information'][1].append(add_info)

    # convert dictionary to DataFrame    
    structured_data = pd.DataFrame(structured_dict)
    # transpose dataframe (switch rows with columns) for a more pleasing view
    structured_data_t = structured_data.T
    # replace empty header with first row (id)
    new_header = structured_data_t.iloc[0]
    structured_data_t = structured_data_t[1:]
    structured_data_t.columns = new_header
    print(structured_data_t)
    # save DataFrame as csv file
    structured_data_t.to_csv('Structured_Data.csv')
