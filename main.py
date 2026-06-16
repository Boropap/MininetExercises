#sudo python3 main.py
#sudo mn -c

from mininet.topo import Topo
from mininet.net import Mininet
from mininet.cli import CLI
from mininet.log import setLogLevel

class MyTopo(Topo):#Topologia é descrita

    def build(self):
        #LAN 2 
        d1 = self.addHost('d1', ip='172.16.2.1/24', defaultRoute = 'via 172.16.2.254')
        d2 = self.addHost('d2', ip='172.16.2.2/24', defaultRoute = 'via 172.16.2.254')
        d3 = self.addHost('d3', ip='172.16.2.3/24', defaultRoute = 'via 172.16.2.254')
        d4 = self.addHost('d4', ip='172.16.2.4/24', defaultRoute = 'via 172.16.2.254')
        d5 = self.addHost('d5', ip='172.16.2.5/24', defaultRoute = 'via 172.16.2.254')

        #LAN 3 
        a1 = self.addHost('a1', ip='172.16.3.1/24', defaultRoute = 'via 172.16.3.254')
        a2 = self.addHost('a2', ip='172.16.3.2/24', defaultRoute = 'via 172.16.3.254')
        a3 = self.addHost('a3', ip='172.16.3.3/24', defaultRoute = 'via 172.16.3.254')
        a4 = self.addHost('a4', ip='172.16.3.4/24', defaultRoute = 'via 172.16.3.254')
        a5 = self.addHost('a5', ip='172.16.3.5/24', defaultRoute = 'via 172.16.3.254')        
        
        #Router
        r1 = self.addHost('r1', ip='172.16.2.254/24')

        #Switch
        switchLan2 = self.addSwitch('switchLan2')
        switchLan3 = self.addSwitch('switchLan3')

        #Links (with ports)

        #Switches and Router
        self.addLink(r1,switchLan2, intfName0 = 'r1-eth0', params1 = {'ip': '172.16.2.254/24'})
        self.addLink(r1,switchLan3, intfName1 = 'r1-eth1', params1 = {'ip': '172.16.3.254/24'})
        
        #Switch lan 2 and hosts
        self.addLink(switchLan2,d1)
        self.addLink(switchLan2,d2)
        self.addLink(switchLan2,d3)
        self.addLink(switchLan2,d4)
        self.addLink(switchLan2,d5)
        #Switch lan 3 and hosts
        self.addLink(switchLan3,a1)
        self.addLink(switchLan3,a2)
        self.addLink(switchLan3,a3)
        self.addLink(switchLan3,a4)
        self.addLink(switchLan3,a5)
        
def runProject():
    
    topo = MyTopo() # Where topology is instanciated
    net = Mininet(topo = topo) # Refers to the topology

    net.start()

    r1 = net.get('r1') # Get the router1 node created by MyTopo

    #Enabling ip_fowarding since its deactivate by default on linux
    r1.cmd('sysctl net.ipv4.ip_forward=1')
    
    # Routing all options for route 1
    r1.cmd('ip route add 192.168.10.0/24 via 10.1.0.2') # R1 to reach lan 2
    r1.cmd('ip route add 192.168.125.0/24 via 10.6.0.2') # R1 to reach lan 3
    #r1.cmd('ip route add 172.18.0.0/12 via 10.6.0.2') # R1 to DMZ

    
    CLI(net)
    net.stop()


if __name__ == '__main__':
    
    setLogLevel('info')
    
    runProject()