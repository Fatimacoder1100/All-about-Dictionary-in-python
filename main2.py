#Country codes
country_codes = {
    'Pakistan': '92',
    'China': '86',
    'Nepal': '977'
}

print("Country code for Pakistan -")
print(country_codes.get('Pakistan', 'Not found'))

print("Country code for China -")
print(country_codes.get('China', 'Not found'))


print("Country code for Nepal -")
print(country_codes.get('Nepal', 'Not found'))
