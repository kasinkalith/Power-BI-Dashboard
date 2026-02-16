import psutil
import time
import pyodbc
#conn = pyodbc.connect('DRIVER={SQL Server};SERVER=MOHAMED_ABRAR\ABRAR;DATABASE=system;Trusted_Connection=yes;')

con = pyodbc.connect('DRIVER={SQL Server};SERVER=DELLROSE\\SQLEXPRESS;DATABASE=system_information;Trusted_Connection=yes;')

cursor=con.cursor()

while 1==1:
    CPU=psutil.cpu_percent()
    memory=psutil.virtual_memory()[2]
    cpu_intterupts=psutil.cpu_stats()[1]
    cpu_calls=psutil.cpu_stats()[3]
    memory_used=psutil.virtual_memory()[3]
    memory_free=psutil.virtual_memory()[4]

    bytes_send=psutil.net_io_counters()[0]
    bytes_received=psutil.net_io_counters()[1]
    disk_usage=psutil.disk_usage('/')[3]
    cursor.execute('insert into performance values (GETDATE(),'
                    + str(CPU)+','
                    +str(memory)+','
                    +str( cpu_intterupts)+','
                    +str(cpu_calls)+','
                    +str(memory_used)+','
                    +str(memory_free)+','
                    +str(bytes_send)+','
                    +str(bytes_received)+','
                    +str(disk_usage)+')'
                    )
    con.commit()
    print(memory)
    time.sleep(1)