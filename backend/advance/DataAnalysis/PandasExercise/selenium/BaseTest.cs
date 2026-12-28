using OpenQA.Selenium;
using OpenQA.Selenium.Chrome;
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace seleniumfirst
{
    public  class BaseTest
    {

        public Properties prop = new Properties();

        [SetUp]
        public void Setup()
        {
            // Initialize the ChromeDriver
            //   driver = new ChromeDriver();

            prop.Load(CommonUtils.customPath);
            IWebDriver driver = DriverFactory.getBrowser(prop.GetProperty("browser"));
            //PropertiesCollection.driver = new ChromeDriver();
            driver.Navigate().GoToUrl(prop.GetProperty("URL"));
        }


    }
}
