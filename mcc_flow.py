from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC




import time
import datetime



class rec_creation():
    def mcc_flow(self):
        try:
            # Initialize WebDriver
            driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

            driver.maximize_window()

            baseurl = "https://biztraq.azurewebsites.net/Auth/Login"
            usr_name1 = "mcc.support"
            pass1 = "MCC.COBAIT.123"

            start_time = time.time()
            driver.get(baseurl)

            end_time = time.time()
            loading_time = end_time - start_time
            print(f"Biztraq Landing Page loading time: {loading_time:.2f} seconds")

            # Locate username field and log in
            try:
                username = driver.find_element(By.XPATH,
                                               "/html/body/div[1]/app-root/app-login/div/div[1]/div/div[2]/div[1]/input")
                if username is not None:
                    print("User Name Element found")
                username.clear()
                username.send_keys(usr_name1)
                print("Username entered.")
                time.sleep(3)
            except NoSuchElementException:
                print("Username field not found. Skipping this step.")

            # Locate and click the next button
            try:
                nxt_btn = driver.find_element(By.XPATH,
                                              "/html/body/div[1]/app-root/app-login/div/div[1]/div/div[2]/div[2]/button")
                nxt_btn.click()
                print("Next button clicked.")
                time.sleep(3)
            except NoSuchElementException:
                print("Next button not found. Skipping this step.")

            # Locate password field and enter password
            try:
                u_pass = driver.find_element(By.XPATH,
                                              '/html/body/div[1]/app-root/app-login/div/div[1]/div/div[2]/div[2]/input')
                if u_pass is not None:
                    print("Password Element found")
                u_pass.send_keys(pass1)
                print("Password entered.")
                time.sleep(3)
            except NoSuchElementException:
                print("Password field not found. Skipping this step.")

            # Locate and click the login button
            try:
                lg_btn = driver.find_element(By.XPATH,
                                             "/html/body/div[1]/app-root/app-login/div/div[1]/div/div[2]/div[3]/button")
                lg_btn.click()
                print("Login button clicked.")
                time.sleep(5)
            except NoSuchElementException:
                print("Login button not found. Skipping this step.")

            # Check if login was successful
            try:
                if lg_btn is not None:
                    print("1. Login success")
                else:
                    print("Login failed.")
            except Exception as e:
                print(f"Error checking login status: {e}")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")

        time.sleep(5)

        # 1.TestCase for MCC Patient mdl load


#        pt_mdl= driver.find_element(By.XPATH,
#                                    "/html/body/div[1]/app-root/app-layout/div/main-nav/mat-drawer-container/mat-drawer/div/mat-nav-list/app-menu-list-item[5]/a/div/span[1]")
#        if pt_mdl is not None:
#            print("Patient Module Found")
#        else:
#           print("not found")

#        driver.execute_script("arguments[0].click();", pt_mdl)
#        time.sleep(5)



#        try:
#            start_time = time.time()

#            act_case = driver.find_element(By.XPATH,
#                                           "/html/body/div[1]/app-root/app-layout/div/main-nav/mat-drawer-container/mat-drawer/div/mat-nav-list/app-menu-list-item[5]/div[1]/app-menu-list-item[1]/a/div/span[1]")

#           act_case.click()
#            print("Active cases clicked.")

#            time.sleep(25)

#            end_time = time.time()



        # Calculate and print the loading time
#            loading_time = end_time - start_time
#           print(f"Active Cases page loading time: {loading_time:.2f} seconds")

#        except (NoSuchElementException, TimeoutException) as e:
#            print(f"Error loading Active Cases page: {e}")

#        except Exception as e:
#          print(f"An unexpected error occurred: {e}")

        #Switch UI
        try:
            new_ui= driver.find_element(By.XPATH,
                                    "/html/body/div[1]/app-root/app-main-nav-layout/div/main-nav/app-toolbar/mat-toolbar/mat-toolbar-row/div/mat-slide-toggle")
            if new_ui is not None:
                print("Switch To New UI")
            else:
                print("New not found")
        except Exception as e:
            print(f"Error in New UI Switching: {e}")

        new_ui.click()
        time.sleep(4)

        # Solution nav
        case_managemnt= driver.find_element(By.XPATH,
                                                "/html/body/div[1]/app-root/app-main-nav-layout/div/main-nav/mat-drawer-container/mat-drawer-content/div/app-solution-dashboard/div/solution-gallery-view/div/div[2]/div[1]/solution-item-view/div/div")
        case_managemnt.click()

        if case_managemnt is not None:
            print("Case Managemnt Found")
        else:
            print("Case Management Not Found")

        time.sleep(4)


        # solution navigation
        ref_pi = driver.find_element(By.XPATH,
                                    " /html/body/div[1]/app-root/app-main-nav-layout/div/main-nav/mat-drawer-container/mat-drawer-content/div/app-solution-landing-view/div[2]/app-solution-home/solution-gallery-view/div/div[2]/div[3]/solution-item-view/div/div ")
        ref_pi.click()
        time.sleep(5)

#        ref_pi= driver.find_element(By.XPATH,
#                                    "/html/body/div[1]/app-root/app-layout/div/main-nav/mat-drawer-container/mat-drawer/div/mat-nav-list/app-menu-list-item[5]/div[1]/app-menu-list-item[3]/a/div/span[1]")
#        ref_pi.click()
#        time.sleep(13)

#        visit_mdl= driver.find_element(By.XPATH,
#                                       "/html/body/div[1]/app-root/app-layout/div/main-nav/mat-drawer-container/mat-drawer/div/mat-nav-list/app-menu-list-item[5]/div[1]/app-menu-list-item[4]/a/div/span[1]")
#        visit_mdl.click()
#       time.sleep(15)


        # add record

        try:
            # Locate and click the "Add Record" button
            add_new_rec = driver.find_element(By.XPATH,
                                              "/html/body/div[1]/app-root/app-main-nav-layout/div/main-nav/mat-drawer-container/mat-drawer-content/div/app-solution-landing-view/div[2]/documents/div/div/mat-tab-group/mat-tab-header/div[2]/div/div/div[1]/div[1]/button/span[1]/mat-icon")
            driver.execute_script("arguments[0].click();", add_new_rec)
            print("Add record button clicked.")
            time.sleep(6)
        except NoSuchElementException:
            print("Add record button not found. Skipping this step.")
        except Exception as e:
            print(f"An error occurred while clicking the add record button: {e}")

        # Iframe
        wait = WebDriverWait(driver, 15)
        modal = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "mat-dialog-container")))
        time.sleep(4)

        f_name= driver.find_element(By.XPATH,
                                    "/html/body/div[19]/div[2]/div/mat-dialog-container/app-event-detail/div/div/form/div[2]/div[2]/div/div[1]/mat-card/mat-card-content/div/div/div/div[2]/div/span")


        f_name.send_keys("Mr Pascal")



        if modal is not None:
            print("Title found")
        else:
            print(" Title not found")









test_obj = rec_creation()
test_obj.mcc_flow()
