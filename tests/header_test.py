"""Auto tests for verifying web elements in the Header of the site"""
import allure

from pages.header_page import HeaderPage as hPage
from test_data.header_data import HeaderData as hPD


@allure.epic("Test Header")
class TestHeaderPage:
    class TestUnauthorizedHeaderPage:
        class TestUnHdPageStructure:
            @allure.title("Verify presence and visibility of the Header for an unauthorized user")
            def test_hpu_01_01_verify_unauth_header_presence_and_visibility(self, driver, main_page_open):
                page = hPage(driver)
                page_content_presence = page.check_header_presence()
                page_content_visibility = page.check_header_visibility()
                assert page_content_presence, "The Header is absent in DOM"
                assert page_content_visibility, "The Header is invisible for an unauthorized user"

            @allure.title("""Verify composition, visibility of elements on the 1st-6th levels of nesting in the Header
            for an unauthorized user""")
            def test_hpu_01_02_verify_unauth_header_structure_and_visibility(self, driver, main_page_open):
                page = hPage(driver)
                structure_of_1st_level = page.get_structure_of_1st_level()
                visibility_of_elements_on_1st_level = page.check_elements_visibility_on_1st_level_in_header()
                structure_of_2nd_level = page.get_structure_of_2nd_level()
                visibility_of_elements_on_2nd_level = page.check_elements_visibility_on_2nd_level_in_header()
                structure_of_3rd_level = page.get_structure_of_3rd_level()
                visibility_of_elements_on_3rd_level = page.check_elements_visibility_on_3rd_level_in_header()
                structure_of_4th_level = page.get_structure_of_4th_level()
                visibility_of_elements_on_4th_level = page.check_elements_visibility_on_4th_level_in_header()
                structure_of_5th_level = page.get_structure_of_5th_level()
                visibility_of_elements_on_5th_level = page.check_elements_visibility_on_5th_level_in_header()
                structure_of_6th_level = page.get_structure_of_6th_level()
                invisibility_of_elements_on_6th_level = page.check_elements_invisibility_on_6th_level_in_header()
                assert structure_of_1st_level, "The Header is empty"
                assert visibility_of_elements_on_1st_level, "1th-level elements are invisible"
                assert structure_of_2nd_level, "Elements on the 2nd level are absent in the Header"
                assert visibility_of_elements_on_2nd_level, "2nd-level elements are invisible"
                assert structure_of_3rd_level, "Elements on the 3rd level are absent in the Header"
                assert visibility_of_elements_on_3rd_level, "3rd-level elements are invisible"
                assert structure_of_4th_level, "Elements on the 4th level are absent in the Header"
                assert visibility_of_elements_on_4th_level, "4th-level elements are invisible"
                assert structure_of_5th_level, "Elements on the 5th level are absent in the Header"
                assert visibility_of_elements_on_5th_level, "5th-level elements are invisible"
                assert structure_of_6th_level, "Elements on the 6th level are absent in the Header"
                assert invisibility_of_elements_on_6th_level, "6th-level elements are visible"

            @allure.title("""test_hpu_01.03 Verify presence, visibility of links, buttons in the Header 
            for an unauthorized user""")
            def test_hpu_01_03_verify_unauth_header_structural_elements(self, driver, main_page_open):
                page = hPage(driver)
                header_links_unauth = page.get_list_of_links_unauth()
                header_buttons_unauth = page.get_buttons_unauth_list()
                more_button_presence = page.check_more_button_presence()
                more_button_visibility = page.check_more_button_visibility()
                assert header_links_unauth, "Links are absent in the Header"
                assert header_buttons_unauth, "Buttons are absent in the Header"
                assert more_button_presence, "The 'More' button is absent in the Header"
                assert more_button_visibility, "The 'More' button is invisible"

        class TestUnHdPageText:
            @allure.title("""test_hpu_02.01 Verify values of the text in links, buttons iin the Header 
            for an unauthorized user""")
            def test_hpu_02_01_verify_unauth_text_in_links_and_buttons(self, driver, main_page_open):
                page = hPage(driver)
                direct_links_text = page.get_text_in_direct_links_unauth()
                links_in_more_text = page.get_text_of_links_in_more()
                buttons_text = page.get_text_in_buttons_unauth()
                ru_en_buttons_text = page.get_text_in_ru_en_buttons()
                assert all(element in hPD.links_text_unauth for element in direct_links_text), \
                    "Text in links in section 2 mismatches valid values"
                assert all(element in hPD.links_text_unauth for element in links_in_more_text), \
                    "Text in links in section 3 mismatches valid values"
                assert all(element in hPD.buttons_text for element in buttons_text), \
                    "Text in buttons mismatches valid values"
                assert all(element in hPD.ru_en_buttons_text for element in ru_en_buttons_text), \
                    "Text in 'ru-en' buttons mismatches valid values"

        class TestUnHdPageImages:
            @allure.title("""Verify presence, visibility and attributes of the image in the Logo link in the Header 
               on the Start Unauthorized Page""")
            def test_hpu_03_01_verify_unauth_logo_image(self, driver, main_page_open):
                page = hPage(driver)
                logo_image_presence = page.check_unauth_logo_image_presence()
                logo_image_visibility = page.check_unauth_logo_image_visibility()
                image_xmlns = page.get_xmlns_of_unauth_logo_image()
                assert logo_image_presence, "An image in the Logo link is absent on the page"
                assert logo_image_visibility, "The Logo image is invisible"
                assert image_xmlns, "The xmlns attribute value of the Logo image is empty"
                assert image_xmlns == hPD.logo_image_xmlns, \
                    "The xmlns attribute of the Logo image mismatches valid value"

            @allure.title("Verify size of the image in the Logo link in the Header on the Start Unauthorized Page")
            def test_hpu_03_02_verify_unauth_logo_image_size(self, driver, main_page_open):
                page = hPage(driver)
                image_size = page.get_size_of_unauth_logo_image()
                image_size_change = page.check_size_changes_of_unauth_logo_image()
                assert image_size != 0, f"The image in the Logo image has not size"
                assert image_size_change, "The Logo image size is changed"

        class TestUnHdPageLinks:
            @allure.title("""test_hpu.04.01 Verify clickability, href, status code of links in the Header 
            for an unauthorized user""")
            def test_hpu_04_01_verify_unauth_header_links(self, driver, main_page_open):
                page = hPage(driver)
                links_clickability = page.check_links_clickability_unauth()
                links_href = page.get_links_href_unauth()
                link_status_codes = page.get_links_status_codes_unauth()
                assert links_clickability, "Links are unclickable"
                assert links_href, "Links href are empty"
                assert all(element in hPD.set_unauth for element in links_href), \
                    "Attributes 'href' of links mismatch valid values"
                assert all(element in hPD.link_status_codes for element in link_status_codes), \
                    "Status codes of links mismatch valid values"

            @allure.title("""test_hpu.04.02 Verify the list of direct links in the Header 
            for an unauthorized user""")
            def test_hpu_04_02_verify_unauth_direct_links(self, driver, main_page_open):
                page = hPage(driver)
                direct_links = page.get_direct_links_unauth_list()
                direct_links_visibility = page.check_direct_links_unauth_visibility()
                assert direct_links, "Links are not collected in the list"
                assert direct_links_visibility, "Direct links are invisible"

            @allure.title("""test_hpu.04.03 Verify the list of direct internal links in the Header 
            for an unauthorized user """)
            def test_hpu_04_03_verify_unauth_direct_internal_links_list(self, driver, main_page_open):
                page = hPage(driver)
                direct_internal_links = page.get_direct_internal_links_unauth_list()
                assert direct_internal_links, "Links are not collected in the list"

            @allure.title("""test_hpu.04.03.01 Verify if 3 direct internal links in the Header 
            for an unauthorized user lead to correct pages after clicking""")
            def test_hpu_04_03_01_verify_unauth_direct_internal_links_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_pages = page.click_on_direct_internal_links_in_header_unauth()
                assert all(element in hPD.set_unauth for element in opened_pages), \
                    "Some of direct internal links lead to incorrect pages after clicking"

            @allure.title("""test_hpu_04.03.02 Verify the About link in the Header for an unauthorized user""")
            def test_hpu_04_03_02_verify_unauth_about_link(self, driver, main_page_open):
                page = hPage(driver)
                about_link_unauth = page.get_about_link_unauth()
                about_link_unauth_visibility = page.check_about_link_unauth_visibility()
                assert about_link_unauth, "The About link is absent in the Header"
                assert about_link_unauth_visibility, "The About link is invisible"

            @allure.title("""test_hpu_04.03.03 Verify if the About link in the Header for an unauthorized user 
              leads to a correct page after clicking""")
            def test_hpu_04_03_03_verify_unauth_about_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_page = page.click_on_about_link_unauth()
                assert opened_page in hPD.set_unauth, "The About link leads to an incorrect page after clicking"

            @allure.title("""test_hpu_04.03.04 Verify the Registration link in the Header for an unauthorized user""")
            def test_hpu_04_03_04_verify_unauth_registration_link(self, driver, main_page_open):
                page = hPage(driver)
                registration_link_unauth = page.get_registration_link_unauth()
                registration_link_unauth_visibility = page.check_registration_link_unauth_visibility()
                assert registration_link_unauth, "The Registration link is absent in the Header"
                assert registration_link_unauth_visibility, "The Registration link is invisible"

            @allure.title("""test_hpu_04.03.05 Verify if the Registration link in the Header for an unauthorized user 
              leads to a correct page after clicking""")
            def test_hpu_04_03_05_verify_unauth_registration_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_page = page.click_on_registration_link_unauth()
                assert opened_page in hPD.set_unauth, "The Registration link leads to an incorrect page after clicking"

            @allure.title("""test_hpu_04.03.06 Verify the Logo link in the Header for an unauthorized user""")
            def test_hpu_04_03_06_verify_unauth_logo_link(self, driver, main_page_open):
                page = hPage(driver)
                logo_link_unauth = page.get_logo_link_unauth()
                logo_link_unauth_visibility = page.check_logo_link_unauth_visibility()
                assert logo_link_unauth, "The Logo link is absent in the Header"
                assert logo_link_unauth_visibility, "The Logo link is invisible"

            @allure.title("""test_hpu_04.03.07 Verify if the Logo link in the Header for an unauthorized user 
            doesn't refresh the current page or lead to other pages after clicking""")
            def test_hpu_04_03_07_verify_unauth_logo_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                handles_before = driver.window_handles
                initial_page_source = page.driver.page_source
                initial_page_url = page.driver.current_url
                current_page_url = page.click_on_logo_link_unauth()
                handles_after = driver.window_handles
                current_page_source = page.driver.page_source
                assert len(handles_before) == len(handles_after), "The number of open tabs changed after clicking"
                assert initial_page_source == current_page_source, \
                    "The Logo link in the Header refreshes the page after clicking"
                assert initial_page_url == current_page_url, \
                    "The Logo link in the Header leads to some page after clicking"

            @allure.title("""test_hpu.04.04 Verify the list of direct external links in the Header 
            for an unauthorized user """)
            def test_hpu_04_04_verify_unauth_direct_external_links_list(self, driver, main_page_open):
                page = hPage(driver)
                direct_external_links = page.get_direct_external_links_unauth_list()
                assert direct_external_links, "Links are not collected in the list"

            @allure.title("""test_hpu.04.04.01 Verify if direct external links in the Header (the Telegram link)
            for an unauthorized user lead to correct pages after clicking""")
            def test_hpu_04_04_01_verify_unauth_direct_external_links_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_pages = page.click_on_direct_external_links_in_header_unauth()
                assert all(element in hPD.set_unauth for element in opened_pages), \
                    "Some of direct external links lead to incorrect pages after clicking"

            @allure.title("""test_hpu.04.05 Verify the list of links in the Header's dropdown
            for an unauthorized user""")
            def test_hpu_04_05_verify_unauth_dropdown_links_list(self, driver, main_page_open):
                page = hPage(driver)
                dropdown_links = page.get_dropdown_links_unauth_list()
                dropdown_links_invisibility = page.check_dropdown_links_unauth_invisibility()
                dropdown_links_visibility = page.check_dropdown_links_unauth_visibility()
                assert dropdown_links, "Links in the Header's dropdown are not collected in the list"
                assert dropdown_links_invisibility, "Links in the Header's dropdown are visible before clicking"
                assert dropdown_links_visibility, "Links in the Header's dropdown are invisible after clicking"

            @allure.title("""test_hpu.04.06 Verify the list of internal links in the Header's dropdown 
            for an unauthorized user""")
            def test_hpu_04_06_verify_unauth_dropdown_internal_links_list(self, driver, main_page_open):
                page = hPage(driver)
                internal_links_in_dropdown = page.get_dropdown_internal_links_unauth_list()
                assert internal_links_in_dropdown, "Internal links are not collected in the list"

            @allure.title("""test_hpu.04.06.01 Verify if internal links in the Header's dropdown 
            for an unauthorized user lead to correct pages after clicking""")
            def test_hpu_04_06_01_verify_unauth_dropdown_internal_links_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_pages = page.click_on_dropdown_internal_links_in_header_unauth()
                assert all(element in hPD.set_unauth for element in opened_pages), \
                    "Some of dropdown internal links lead to incorrect pages after clicking"

            @allure.title("""test_hpu_04.06.02 Verify the Contacts link in the Header for an unauthorized user""")
            def test_hpu_04_06_02_verify_unauth_contacts_link(self, driver, main_page_open):
                page = hPage(driver)
                contacts_link_unauth = page.get_contacts_link_unauth()
                contacts_link_unauth_visibility = page.check_contacts_link_unauth_visibility()
                assert contacts_link_unauth, "The Contacts link is absent in the Header"
                assert contacts_link_unauth_visibility, "The Contacts link is invisible"

            @allure.title("""test_hpu_04.06.03 Verify if the Contacts link in the Header for an unauthorized user 
              leads to a correct page after clicking""")
            def test_hpu_04_06_03_verify_unauth_contacts_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_page = page.click_on_contacts_link_unauth()
                assert opened_page in hPD.set_unauth, "The Contacts link leads to an incorrect page after clicking"

            @allure.title("""test_hpu_04.06.04 Verify the Specialists link in the Header for an unauthorized user""")
            def test_hpu_04_06_04_verify_unauth_specialists_link(self, driver, main_page_open):
                page = hPage(driver)
                specialists_link_unauth = page.get_specialists_link_unauth()
                specialists_link_unauth_visibility = page.check_specialists_link_unauth_visibility()
                assert specialists_link_unauth, "The Specialists link is absent in the Header"
                assert specialists_link_unauth_visibility, "The Specialists link is invisible"

            @allure.title("""test_hpu_04.06.05 Verify if the Specialists link in the Header for an unauthorized user 
              leads to a correct page after clicking""")
            def test_hpu_04_06_05_verify_unauth_specialists_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_page = page.click_on_specialists_link_unauth()
                assert opened_page in hPD.set_unauth, "The Specialists link leads to an incorrect page after clicking"

            @allure.title("""test_hpu_04.06.06 Verify the Contributors link in the Header for an unauthorized user""")
            def test_hpu_04_06_06_verify_unauth_contributors_link(self, driver, main_page_open):
                page = hPage(driver)
                contributors_link_unauth = page.get_contributors_link_unauth()
                contributors_link_unauth_visibility = page.check_contributors_link_unauth_visibility()
                assert contributors_link_unauth, "The Contributors link is absent in the Header"
                assert contributors_link_unauth_visibility, "The Contributors link is invisible"

            @allure.title("""test_hpu_04.06.07 Verify if the Contributors link in the Header for an unauthorized user 
              leads to a correct page after clicking""")
            def test_hpu_04_06_07_verify_unauth_contributors_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_page = page.click_on_contributors_link_unauth()
                assert opened_page in hPD.set_unauth, "The Contributors link leads to an incorrect page after clicking"

            @allure.title("""test_hpu_04.06.08 Verify the Used Resources link in the Header for an unauthorized user""")
            def test_hpu_04_06_08_verify_unauth_used_resources_link(self, driver, main_page_open):
                page = hPage(driver)
                used_resources_link_unauth = page.get_used_resources_link_unauth()
                used_resources_link_unauth_visibility = page.check_used_resources_link_unauth_visibility()
                assert used_resources_link_unauth, "The Used Resources link is absent in the Header"
                assert used_resources_link_unauth_visibility, "The Used Resources link is invisible"

            @allure.title("""test_hpu_04.06.09 Verify if the Used Resources link in the Header for an unauthorized user 
              leads to a correct page after clicking""")
            def test_hpu_04_06_09_verify_unauth_used_resources_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_page = page.click_on_used_resources_link_unauth()
                assert opened_page in hPD.set_unauth, "The Used Resources link leads to an incorrect page"

            @allure.title("""test_hpu.04.07 Verify the list of external links in the Header's dropdown 
            for an unauthorized user""")
            def test_hpu_04_07_verify_unauth_dropdown_external_links_list(self, driver, main_page_open):
                page = hPage(driver)
                external_links_in_dropdown = page.get_dropdown_external_links_unauth_list()
                assert external_links_in_dropdown, "External links are not collected in the list"

            @allure.title("""test_hpu_04.07.01 Verify the Donate link in the Header for an unauthorized user""")
            def test_hpu_04_07_01_verify_unauth_donate_link(self, driver, main_page_open):
                page = hPage(driver)
                donate_link_unauth = page.get_donate_link_unauth()
                donate_link_unauth_visibility = page.check_donate_link_unauth_visibility()
                assert donate_link_unauth, "The Donate link is absent in the Header"
                assert donate_link_unauth_visibility, "The Donate link is invisible"

            @allure.title("""test_hpu.04.07.02 Verify if the Donate link in the Header for an unauthorized user 
            leads to a correct page after clicking""")
            def test_hpu_04_07_02_verify_unauth_donate_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_page = page.click_on_Donate_link_unauth()
                assert opened_page in hPD.set_unauth, "The Donate link leads to an incorrect page after clicking"

            @allure.title("""test_hpu_04.07.03 Verify the GitHub link in the Header for an unauthorized user""")
            def test_hpu_04_07_03_verify_unauth_github_link(self, driver, main_page_open):
                page = hPage(driver)
                github_link_unauth = page.get_github_link_unauth()
                github_link_unauth_visibility = page.check_github_link_unauth_visibility()
                assert github_link_unauth, "The GitHub link is absent in the Header"
                assert github_link_unauth_visibility, "The GitHub link is invisible"

            @allure.title("""test_hpu.04.07.04 Verify if the GitHub link in the Header for an unauthorized user 
            leads to a correct page after clicking""")
            def test_hpu_04_07_04_verify_unauth_github_link_navigation(self, driver, main_page_open):
                page = hPage(driver)
                opened_page = page.click_on_GitHub_link_unauth()
                assert opened_page in hPD.set_unauth, "The GitHub link leads to an incorrect page after clicking"

        class TestUnHdPageButtons:
            @allure.title("""test_hpu.05.01 Verify visibility of buttons in the Header for an unauthorized user""")
            def test_hpu_05_01_verify_unauth_header_buttons(self, driver, main_page_open):
                page = hPage(driver)
                unauth_buttons_visibility = page.check_buttons_unauth_visibility()
                assert unauth_buttons_visibility, "Buttons are invisible"

            @allure.title("""test_hpu.05.02 Verify the list of the 'ru', 'en' buttons in the Header  
            for an unauthorized user""")
            def test_hpu_05_02_verify_unauth_ru_en_buttons(self, driver, main_page_open):
                page = hPage(driver)
                unauth_ru_en_buttons = page.get_ru_en_buttons_unauth_list()
                unauth_ru_en_buttons_visibility = page.check_ru_en_buttons_unauth_visibility()
                assert unauth_ru_en_buttons, "The 'ru' and 'en' buttons are absent in the Header"
                assert unauth_ru_en_buttons_visibility, "The 'ru' and 'en' buttons are invisible"

            @allure.title("""test_hpu_05.03 Verify the 'RU' button clickability in the Header  
            for an unauthorized user""")
            def test_hpu_05_03_verify_unauth_ru_button_clickability(self, driver, main_page_open):
                page = hPage(driver)
                is_ru_button_clickable = page.is_ru_button_clickable()
                assert is_ru_button_clickable, "The 'RU' button in the Header is not clickable"

            @allure.title("""test_hpu_05.04 Verify switching to 'RU' language for an unauthorized user""")
            def test_hpu_05_04_verify_unauth_switching_to_ru_language(self, driver, main_page_open):
                page = hPage(driver)
                text_ru = page.check_language_change_ru_unauth()
                assert text_ru == hPD.title_text_ru_unauth, "RU language isn't enabled after clicking the 'RU' button"

            @allure.title("""test_hpu_05.05 Verify the 'EN' button clickability in the Header  
            for an unauthorized user""")
            def test_hpu_05_05_verify_unauth_en_button_clickability(self, driver, main_page_open):
                page = hPage(driver)
                is_en_button_clickable = page.is_en_button_clickable()
                assert is_en_button_clickable, "The 'EN' button in the Header is not clickable"

            @allure.title("""test_hpu_05.06 Verify switching to 'EN' language for an unauthorized user""")
            def test_hpu_05_06_verify_unauth_switching_to_en_language(self, driver, main_page_open):
                page = hPage(driver)
                text_en = page.check_language_change_en_unauth()
                assert text_en == hPD.title_text_en_unauth, "EN language isn't enabled after clicking the 'EN' button"

            @allure.title("""test_hpu.05.07 Verify the More button in the Header for an unauthorized user""")
            def test_hpu_05_07_verify_unauth_more_button(self, driver, main_page_open):
                page = hPage(driver)
                unauth_more_button = page.get_more_button_unauth()
                unauth_more_button_visibility = page.check_more_button_unauth_visibility()
                assert unauth_more_button, "The More button is absent in the Header"
                assert unauth_more_button_visibility, "The More button is invisible"

            @allure.title("""test_hpu_05.08 Verify the dropdown opens/closes after clicking on the More button 
            in the Header for an unauthorized user""")
            def test_hpu_05_08_verify_unauth_more_button_click(self, driver, main_page_open):
                page = hPage(driver)
                button_click = page.check_dropdown_opens_and_closes_unauth()
                assert button_click, "The dropdown isn't open/closed after clicking the 'More' button"

    class TestAuthorizedHeaderPage:
        class TestAuHdPageStructure:
            @allure.title("Verify presence and visibility of the Header for an authorized user")
            def test_hpa_01_01_verify_auth_header_presence_and_visibility(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                page_content_presence = page.check_header_presence()
                page_content_visibility = page.check_header_visibility()
                assert page_content_presence, "The Header is absent in DOM"
                assert page_content_visibility, "The Header is invisible for an authorized user"

            @allure.title("""Verify composition, visibility of elements on the 1st-6th levels of nesting in the Header
            for an authorized user""")
            def test_hpa_01_02_verify_auth_header_structure_and_visibility(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                structure_of_1st_level = page.get_structure_of_1st_level()
                visibility_of_elements_on_1st_level = page.check_elements_visibility_on_1st_level_in_header()
                structure_of_2nd_level = page.get_structure_of_2nd_level()
                visibility_of_elements_on_2nd_level = page.check_elements_visibility_on_2nd_level_in_header()
                structure_of_3rd_level = page.get_structure_of_3rd_level()
                visibility_of_elements_on_3rd_level = page.check_elements_visibility_on_3rd_level_in_header()
                structure_of_4th_level = page.get_structure_of_4th_level()
                visibility_of_elements_on_4th_level = page.check_elements_visibility_on_4th_level_in_header()
                structure_of_5th_level = page.get_structure_of_5th_level()
                visibility_of_elements_on_5th_level = page.check_elements_visibility_on_5th_level_in_header()
                structure_of_6th_level = page.get_structure_of_6th_level()
                invisibility_of_elements_on_6th_level = page.check_elements_invisibility_on_6th_level_in_header()
                assert structure_of_1st_level, "The Header is empty"
                assert visibility_of_elements_on_1st_level, "1th-level elements are invisible"
                assert structure_of_2nd_level, "Elements on the 2nd level are absent in the Header"
                assert visibility_of_elements_on_2nd_level, "2nd-level elements are invisible"
                assert structure_of_3rd_level, "Elements on the 3rd level are absent in the Header"
                assert visibility_of_elements_on_3rd_level, "3rd-level elements are invisible"
                assert structure_of_4th_level, "Elements on the 4th level are absent in the Header"
                assert visibility_of_elements_on_4th_level, "4th-level elements are invisible"
                assert structure_of_5th_level, "Elements on the 5th level are absent in the Header"
                assert visibility_of_elements_on_5th_level, "5th-level elements are invisible"
                assert structure_of_6th_level, "Elements on the 6th level are absent in the Header"
                assert invisibility_of_elements_on_6th_level, "6th-level elements are visible"

            @allure.title("""test_hpa_01.03 Verify presence, visibility of links, buttons in the Header 
            for an authorized user""")
            def test_hpa_01_03_verify_auth_header_structural_elements(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                header_links_auth = page.get_links_auth_list()
                profile_link_presence = page.check_profile_link_presence()
                profile_link_visibility = page.check_profile_link_visibility()
                header_buttons_auth = page.get_buttons_auth_list()
                buttons_visibility = page.check_buttons_auth_visibility()
                ru_en_buttons_presence = page.get_list_of_ru_en_buttons()
                ru_en_buttons_visibility = page.check_ru_en_buttons_visibility()
                more_button_presence = page.check_more_button_presence()
                more_button_visibility = page.check_more_button_visibility()
                logout_button_presence = page.check_logout_button_presence()
                logout_button_visibility = page.check_logout_button_visibility()
                assert header_links_auth, "Links are absent in the Header"
                assert profile_link_presence, "The 'Profile' link is absent in the Header"
                assert profile_link_visibility, "The 'Profile' link is invisible"
                assert header_buttons_auth, "Buttons are absent in the Header"
                assert buttons_visibility, "Buttons are invisible"
                assert ru_en_buttons_presence, "The 'ru' and 'en' buttons are absent in the Header"
                assert ru_en_buttons_visibility, "The 'ru' and 'en' buttons are invisible"
                assert more_button_presence, "The 'More' button is absent in the Header"
                assert more_button_visibility, "The 'More' button is invisible"
                assert logout_button_presence, "The 'Logout' button is absent in the Header"
                assert logout_button_visibility, "The 'Logout' button is invisible"

        class TestAuHdPageText:
            @allure.title("test_hpa.02.01 Verify text in direct links in the Header for an authorized user")
            def test_hpa_02_01_verify_text_in_direct_links_auth(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                direct_links_text = page.get_text_in_direct_links_auth()
                assert direct_links_text, "Text in direct links is absent"
                assert all(element in hPD.links_text_auth for element in direct_links_text), \
                    "Text in direct links mismatches valid value"

            @allure.title("test_hpa.02.02 Verify text in links in 'More' button and buttons "
                          "in the Header for an authorized user")
            def test_hpa_02_02_verify_auth_text_in_links_and_buttons(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                links_in_more_text = page.get_text_of_links_in_more()
                buttons_text = page.get_text_in_buttons_auth()
                ru_en_buttons_text = page.get_text_in_ru_en_buttons()
                assert all(element in hPD.links_text_auth for element in links_in_more_text), \
                    "Text in links in section 3 mismatches valid values"
                assert all(element in hPD.buttons_text for element in buttons_text), \
                    "Text in buttons mismatches valid values"
                assert all(element in hPD.ru_en_buttons_text for element in ru_en_buttons_text), \
                    "Text in 'ru-en' buttons mismatches valid values"

            @allure.title("Verify presence, visibility of the user name in the Header for an authorized user")
            def test_hpa_02_03_verify_auth_user_name(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                user_name_presence = page.check_user_name_presence()
                user_name_visibility = page.check_user_name_visibility()
                assert user_name_presence, "The user name is absent on the page"
                assert user_name_visibility, "The user name is invisible"

        class TestAuHdPageLinks:
            @allure.title("""test_hpa_03.01 Verify clickability, href, status code of links in the Header 
            for an authorized user""")
            def test_hpa_03_01_verify_auth_header_links(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                links_clickability = page.check_links_clickability_auth()
                links_href = page.get_links_href_auth()
                link_status_codes = page.get_links_status_codes_auth()
                assert links_clickability, "Links are unclickable"
                assert links_href, "Links href are empty"
                assert all(element in hPD.set_auth for element in links_href), "Links href mismatch valid values"
                assert all(element in hPD.link_status_codes for element in link_status_codes), \
                    "Status codes of links mismatch valid values"

            @allure.title("""test_hpa.03.02 Verify the list of direct links in the Header for an authorized user """)
            def test_hpa_03_02_verify_auth_direct_links_list(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                direct_links = page.get_direct_links_auth_list()
                direct_links_visibility = page.check_direct_links_visibility_auth()
                assert direct_links, "Links are not collected in the list"
                assert direct_links_visibility, "Direct links are invisible"

            @allure.title("""test_hpa.03.02.00 Verify the list of direct internal links in the Header 
            for an authorized user """)
            def test_hpa_03_02_00_verify_auth_direct_internal_links_list(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                direct_internal_links = page.get_direct_internal_links_auth_list()
                assert direct_internal_links, "Links are not collected in the list"

            @allure.title("""test_hpa.03.02.01 Verify if 5 direct internal links in the Header for an authorized user 
            lead to correct pages after clicking""")
            def test_hpa_03_02_01_verify_auth_direct_internal_links_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_pages = page.click_on_direct_internal_links_in_header_auth()
                assert all(element in hPD.set_auth for element in opened_pages), \
                    "Some of direct internal links lead to incorrect pages after clicking"

            @allure.title("""test_hpa.03.02.02 Verify the list of direct external links in the Header 
            for an authorized user """)
            def test_hpa_03_02_02_verify_auth_direct_external_links_list(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                direct_external_links = page.get_direct_external_links_auth_list()
                assert direct_external_links, "Links are not collected in the list"

            @allure.title("""test_hpa.03.02.03 Verify if direct external links in the Header (the Telegram link)
            for an authorized user lead to correct pages after clicking""")
            def test_hpa_03_02_03_verify_auth_direct_external_links_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_pages = page.click_on_direct_external_links_in_header_auth()
                assert all(element in hPD.set_auth for element in opened_pages), \
                    "Some of direct external links lead to incorrect pages after clicking"

            @allure.title("""test_hpa.03.03 Verify the links list in the Header's dropdown for an authorized user""")
            def test_hpa_03_03_verify_auth_dropdown_links_list(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                dropdown_links = page.get_dropdown_links_auth_list()
                dropdown_links_invisibility = page.check_dropdown_links_invisibility_auth()
                dropdown_links_visibility = page.check_dropdown_links_visibility_auth()
                assert dropdown_links, "Links in the Header's dropdown are not collected in the list"
                assert dropdown_links_invisibility, "Links in the Header's dropdown are visible before clicking"
                assert dropdown_links_visibility, "Links in the Header's dropdown are invisible after clicking"

            @allure.title("""test_hpa.03.03.00 Verify the internal links list in the Header's dropdown 
            for an authorized user""")
            def test_hpa_03_03_00_verify_auth_dropdown_internal_links_list(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                internal_links_in_dropdown = page.get_dropdown_internal_links_auth_list()
                assert internal_links_in_dropdown, "Internal links are not collected in the list"

            @allure.title("""test_hpa.03.03.01 Verify if the internal Groups link #2 in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_01_verify_auth_groups_link2_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page2 = page.click_on_Groups_link_auth2()
                assert opened_page2 in hPD.set_auth, "The Groups link #2 leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.02 Verify if the internal Statistics link #2 in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_02_verify_auth_statistics_link2_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page2 = page.click_on_Statistics_link_auth2()
                assert opened_page2 in hPD.set_auth, "The Statistics link #2 leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.03 Verify if the internal About link #2 in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_03_verify_auth_about_link2_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page2 = page.click_on_About_link_auth2()
                assert opened_page2 in hPD.set_auth, "The About link #2 leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.04 Verify if the internal Contacts link in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_04_verify_auth_contacts_link_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page = page.click_on_Contacts_link_auth()
                assert opened_page in hPD.set_auth, "The Contacts link leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.05 Verify if the internal Specialists link in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_05_verify_auth_specialists_link_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page = page.click_on_Specialists_link_auth()
                assert opened_page in hPD.set_auth, "The Specialists link leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.06 Verify if the internal Contributors link in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_06_verify_auth_contributors_link_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page = page.click_on_Contributors_link_auth()
                assert opened_page in hPD.set_auth, "The Contributors link leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.07 Verify if the internal Used Resources link in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_07_verify_auth_used_resources_link_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page = page.click_on_Used_Resources_link_auth()
                assert opened_page in hPD.set_auth, "The Used Resources link leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.08 Verify if the internal Audiometry link in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_08_verify_auth_audiometry_link_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page = page.click_on_Audiometry_link_auth()
                assert opened_page in hPD.set_auth, "The Audiometry link leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.09 Verify the list of external links in the Header's dropdown 
            for an authorized user""")
            def test_hpa_03_03_09_verify_auth_dropdown_external_links(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                external_links_in_dropdown = page.get_dropdown_external_links_auth_list()
                assert external_links_in_dropdown, "External links are not collected in the list"

            @allure.title("""test_hpa.03.03.10 Verify if the external Telegram link #2 in the Header's dropdown 
            for an authorized user lead to the correct page after clicking""")
            def test_hpa_03_03_10_verify_auth_telegram_links_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page2 = page.click_on_Telegram_link_auth2()
                assert opened_page2 in hPD.set_auth, "The Telegram link #2 leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.11 Verify if the external Donate link in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_11_verify_auth_donate_link_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page = page.click_on_Donate_link_auth()
                assert opened_page in hPD.set_auth, "The Donate link leads to an incorrect page after clicking"

            @allure.title("""test_hpa.03.03.12 Verify if the external GitHub link in the Header's dropdown 
            for an authorized user leads to the correct page after clicking""")
            def test_hpa_03_03_12_verify_auth_github_link_navigation(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                opened_page = page.click_on_GitHub_link_auth()
                assert opened_page in hPD.set_auth, "The GitHub link leads to an incorrect page after clicking"

            @allure.title("""test_hpa_03.04.00 Verify the Logo link in the Header for an authorized user""")
            def test_hpa_03_04_00_verify_auth_logo_link(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                logo_link_auth = page.check_logo_link_auth()
                logo_link_auth_visibility = page.check_logo_link_auth_visibility()
                assert logo_link_auth, "The Logo link is absent in the Header"
                assert logo_link_auth_visibility, "The Logo link is invisible"

            @allure.title("""test_hpa_03.04.01 Verify if the Logo link in the Header 
                             refreshes the current page and doesn't lead to other pages after clicking""")
            def test_hpa_03_04_01_verify_click_auth_logo_link(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                handles_before = driver.window_handles
                initial_page_source = page.driver.page_source
                initial_page_url = page.driver.current_url
                current_page_url = page.click_on_logo_link_auth()
                handles_after = driver.window_handles
                current_page_source = page.driver.page_source
                assert len(handles_before) == len(handles_after), "The number of open tabs changed after clicking"
                assert initial_page_source != current_page_source, \
                    "The Logo link doesn't refresh the page after clicking"
                assert initial_page_url == current_page_url, \
                    "The Logo link in the Header leads to some page after clicking"

            @allure.title("""test_hpa_03.05 Verify the dropdown opens/closes after clicking on the More button 
            in the Header for an authorized user""")
            def test_hpa_03_05_verify_auth_more_button_click(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                button_click = page.check_dropdown_opens_and_closes_auth()
                assert button_click, "The dropdown isn't open/closed after clicking the More button"

            @allure.title("Verify switching of the 'ru', 'en' buttons in the Header for an authorized user")
            def test_hpa_03_06_verify_auth_ru_en_buttons_switching(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                text_ru = page.check_language_change_ru_auth()
                text_en = page.check_language_change_en_auth()
                assert text_ru == hPD.title_text_ru_auth, "RU language isn't enabled after clicking the 'ru' button"
                assert text_en == hPD.title_text_en_auth, "EN language isn't enabled after clicking the 'en' button"

            @allure.title("Verify user logout after clicking the Logout button in the Header for an authorized user")
            def test_hpa_03_07_verify_auth_user_logout_by_logout_button_click(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                button_click = page.check_auth_user_logout()
                assert button_click in hPD.titles_text_unauth, "A user is authorized after clicking the Logout button"

        class TestAuHdPageImages:
            @allure.title("""Verify presence, visibility and attributes of the image in the Logo link in the Header 
               for an authorized user""")
            def test_hpa_04_01_verify_auth_logo_image(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                logo_image_presence = page.check_auth_logo_image_presence()
                logo_image_visibility = page.check_auth_logo_image_visibility()
                image_xmlns = page.get_xmlns_of_auth_logo_image()
                assert logo_image_presence, "An image in the Logo link is absent on the page"
                assert logo_image_visibility, "The Logo image is invisible"
                assert image_xmlns, "The 'xmlns' attribute value of the Logo image is empty"
                assert image_xmlns == hPD.logo_image_xmlns, \
                    "The xmlns attribute of the Logo image mismatches valid value"

            @allure.title("Verify size of the image in the 'Logo' link in the Header for an authorized user")
            def test_hpa_04_02_verify_auth_logo_image_size(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                logo_image_size = page.get_size_of_auth_logo_image()
                logo_image_size_change = page.check_size_changes_of_auth_logo_image()
                logo_image_invisibility = page.check_invisibility_of_auth_logo_image()
                assert logo_image_size != 0, f"The image in the 'Logo' image has not size"
                assert logo_image_size_change, "The 'Logo' image size is changed"
                assert logo_image_invisibility, "The 'Logo' image is hidden"

            @allure.title("Verify presence, visibility of icons in the Header for an authorized user")
            def test_hpa_04_03_verify_auth_icons(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                icons_presence = page.get_list_of_auth_icons()
                icons_visibility = page.check_auth_icons_visibility()
                assert icons_presence, "Icons in the Header are absent"
                assert icons_visibility, "Icons in the Header are invisible"

            @allure.title("""Verify presence, visibility and attributes of the profile avatar in the Header 
               for an authorized user""")
            def test_hpa_04_04_verify_auth_profile_avatar(self, driver, auto_test_user_authorized):
                page = hPage(driver)
                profile_avatar_presence = page.check_auth_profile_avatar_presence()
                profile_avatar_visibility = page.check_auth_profile_avatar_visibility()
                profile_avatar_src = page.get_src_of_auth_profile_avatar()
                profile_avatar_alt = page.get_alt_of_auth_profile_avatar()
                assert profile_avatar_presence, "The profile avatar is absent on the page"
                assert profile_avatar_visibility, "The profile avatar is invisible"
                assert profile_avatar_src, "The 'src' attribute value of the profile avatar is empty"
                assert profile_avatar_src == hPD.profile_avatar_src, \
                    "The 'src' attribute value of the profile avatar mismatches the valid value"
                assert profile_avatar_alt, "The 'alt' attribute value of the profile avatar is empty"
                assert profile_avatar_alt == hPD.profile_avatar_alt, \
                    "The 'alt' attribute value of the profile avatar mismatches the valid value"
