using OpenQA.Selenium;
using OpenQA.Selenium.Chrome;
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace seleniumfirst
{
    public class DriverFactory 
    {

        //use getShape method to get object of type shape 
        public static IWebDriver getBrowser(string drivername)
        {
            if (drivername.Equals("chrome"))
            {
                return PropertiesCollection.driver = new ChromeDriver(); ;
            }
            return null;
        }
    }
}
