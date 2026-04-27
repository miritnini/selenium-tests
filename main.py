from booking.booking import Booking

with Booking() as bot:
    bot.land_first_page()
    bot.change_language("English (US)")
    #bot.change_currency("USD")
    bot.search_place("New York")
    bot.select_check_in_date("A weekend", "May", 2026)
    #bot.select_number_of_people(2,0,1)
    bot.submit()
