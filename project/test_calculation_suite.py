


def make_suite():
    arithmetic_tests = [
    
    
    
    
    
if __name__ == '__main__':
     # unittest.main(verbosity=2)
     #create a test suite with your test cases
     test_suite = unittest.TestLoader().loadTestsFromTestCase(TestCalculations)
     
     #Create a TextTestRunner instance and run the tests with verbosity level 2
     test_runner = unittest.TextTestRunner(verbosity=2)
     test_runner.run(test_suite)
