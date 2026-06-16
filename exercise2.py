#sudo python3 main.py
#sudo mn -c

from mininet.topo import Topo
from mininet.net import Mininet
from mininet.cli import CLI
from mininet.log import setLogLevel

class MyTopo(Topo):#Topologia é descrita

    def build(self):
        #LAN 1 
        pc1 = self.addHost('pc1', ip='192.168.1.10/24', defaultRoute = 'via 192.168.1.1')
        pc2 = self.addHost('pc2', ip='192.168.1.20/24', defaultRoute = 'via 192.168.1.1')
        impressora = self.addHost('impressora', ip='192.168.1.30/24', defaultRoute = 'via 192.168.1.1')

        #LAN 2 
        pc3 = self.addHost('pc3', ip='192.168.2.10/24', defaultRoute = 'via 192.168.2.1')
        pc4 = self.addHost('pc4', ip='192.168.2.20/24', defaultRoute = 'via 192.168.2.1')
        servidor = self.addHost('servidor', ip='192.168.2.30/24', defaultRoute = 'via 192.168.2.1')
        
        #Router
        r1 = self.addHost('r1', ip='192.168.1.1/24')

        #Switch
        switchLan2 = self.addSwitch('switchLan2')
        switchLan3 = self.addSwitch('switchLan3')

        #Links (with ports)

        #Switches and Router
        self.addLink(r1,switchLan2, intfName0 = 'r1-eth0', params1 = {'ip': '192.168.1.1/24'})
        self.addLink(r1,switchLan3, intfName1 = 'r1-eth1', params1 = {'ip': '192.168.2.1/24'})
        
        #Switch lan 2 and hosts
        self.addLink(switchLan2,pc1)
        self.addLink(switchLan2,pc2)
        self.addLink(switchLan2,impressora)
        #Switch lan 3 and hosts
        self.addLink(switchLan3,pc3)
        self.addLink(switchLan3,pc4)
        self.addLink(switchLan3,servidor)
        
def runProject():
    
    topo = MyTopo() # Where topology is instanciated
    net = Mininet(topo = topo) # Refers to the topology

    net.start()

    r1 = net.get('r1') # Get the router1 node created by MyTopo

    #Enabling ip_fowarding since its deactivate by default on linux
    r1.cmd('sysctl net.ipv4.ip_forward=1')
    
    CLI(net)
    net.stop()


if __name__ == '__main__':
    
    setLogLevel('info')
    
    runProject()