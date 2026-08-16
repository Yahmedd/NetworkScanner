import sys
import nmap
import time
import logging
from PySide6.QtWidgets import (QApplication, QMainWindow, QMessageBox, 
                              QGraphicsScene, QGraphicsPixmapItem, QFileDialog, QPushButton)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt
from interface import Ui_MainWindow

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class CustomGraphicsItem(QGraphicsPixmapItem):
    def __init__(self, pixmap, host_data, parent=None):
        super().__init__(pixmap)
        self.host_data = host_data
        self.parent = parent
        self.setAcceptHoverEvents(True)
        
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.parent.show_host_details(self.host_data)

class NetworkScannerApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(NetworkScannerApp, self).__init__()
        self.setupUi(self)
        self.scanner = None
        try:
            self.scanner = nmap.PortScanner()
        except nmap.PortScannerError as e:
            logger.error(f"Nmap initialization error: {e}")
            QMessageBox.critical(self, "Error", "Failed to initialize Nmap. Please ensure Nmap is installed correctly.")
        except Exception as e:
            logger.error(f"Unexpected error during initialization: {e}")
            QMessageBox.critical(self, "Error", f"Unexpected error: {str(e)}")

        self.Analyse.clicked.connect(self.perform_discovery_scan)
        self.Refresh.clicked.connect(self.refresh_results)
        self.start_scan.clicked.connect(self.perform_nmap_scan)

        self.exportButton = QPushButton("Export Results", self)
        self.exportButton.setFixedSize(120, 30) 
        self.exportButton.clicked.connect(self.export_scan_results)

        self.update_button_position()

        self.resizeEvent = self.on_resize

        self.scene = QGraphicsScene()
        self.espace_pc.setScene(self.scene)

    def update_button_position(self):
        button_width = self.exportButton.width()
        button_height = self.exportButton.height()
        window_width = self.width()
        window_height = self.height()
        margin = 10 
        self.exportButton.move(window_width - button_width - margin, window_height - button_height - margin)

    def on_resize(self, event):
        self.update_button_position()
        super().resizeEvent(event)

    def perform_discovery_scan(self):
        try:
            if not all([self.ip1.text(), self.ip2.text(), self.ip3.text(), self.ip4.text(), self.masque.text()]):
                QMessageBox.warning(self, "Input Error", "Please fill in all IP address fields and network mask")
                return

            ip_address = f"{self.ip1.text()}.{self.ip2.text()}.{self.ip3.text()}.{self.ip4.text()}"
            network_mask = self.masque.text()

            if not all(o.isdigit() and 0 <= int(o) <= 255 for o in ip_address.split('.')):
                QMessageBox.warning(self, "Input Error", "Invalid IP address format")
                return

            if not network_mask.isdigit() or not 0 <= int(network_mask) <= 32:
                QMessageBox.warning(self, "Input Error", "Invalid network mask (must be between 0 and 32)")
                return

            cidr = f"{ip_address}/{network_mask}"
            logger.debug(f"Starting discovery scan on {cidr}")

            QMessageBox.information(self, "Scan Started", f"Performing host discovery on {cidr}...")
            start_time = time.time()
            results = self.run_discovery_scan(cidr)
            end_time = time.time()
            self.display_discovery_results(results, start_time, end_time, cidr)
            self.update_dashboard(results)
        except Exception as e:
            logger.error(f"Error in perform_discovery_scan: {e}")
            QMessageBox.critical(self, "Scan Error", f"An error occurred: {str(e)}")

    def run_discovery_scan(self, cidr):
        try:
            if not self.scanner:
                raise Exception("Nmap scanner not initialized")

            self.scanner.scan(hosts=cidr, arguments="-sn -n --max-retries 2")
            results = []
            for host in self.scanner.all_hosts():
                host_info = {
                    'ip': host,
                    'hostname': self.scanner[host].hostname() or 'Unknown',
                    'mac': self.scanner[host].get('addresses', {}).get('mac', 'Unknown'),
                    'vendor': self.scanner[host].get('vendor', {}).get(
                        self.scanner[host].get('addresses', {}).get('mac', ''), 'Unknown'
                    )
                }
                results.append(host_info)
            return results
        except Exception as e:
            logger.error(f"Error in run_discovery_scan: {e}")
            raise

    def perform_nmap_scan(self):
        try:
            if not self.scanner:
                raise Exception("Nmap scanner not initialized")

            if not all([self.scan_ip1.text(), self.scan_ip2.text(), self.scan_ip3.text(), self.scan_ip4.text()]):
                QMessageBox.warning(self, "Input Error", "Please fill in all IP address fields")
                return

            ip_address = f"{self.scan_ip1.text()}.{self.scan_ip2.text()}.{self.scan_ip3.text()}.{self.scan_ip4.text()}"
            scan_option = self.comboBox.currentText()

            if not all(o.isdigit() and 0 <= int(o) <= 255 for o in ip_address.split('.')):
                QMessageBox.warning(self, "Input Error", "Invalid IP address format")
                return

            logger.debug(f"Starting {scan_option} on {ip_address}")
            self.textBrowser.clear()
            self.textBrowser.append(f"Starting {scan_option} at {time.strftime('%Y-%m-%d %H:%M')}")
            self.textBrowser.append(f"Scanning target: {ip_address}")

            scan_args = {
                "TCP SCAN": "-sT -T4 --max-retries 2",
                "UDP SCAN": "-sU -T4 --max-retries 2 --top-ports 100",
                "SYN SCAN": "-sS -T4 --max-retries 2",
                "DISCOVERY SCAN": "--script=discovery",
                "VULNERABILITY SCAN": "-sV --script vuln --max-retries 2",
                "OS DETECTION": "-O --osscan-guess -T4 --max-retries 2"
            }.get(scan_option, "-sn")

            results = self.scanner.scan(ip_address, arguments=scan_args)
            self.display_scan_results(results)
        except Exception as e:
            logger.error(f"Error in perform_nmap_scan: {e}")
            QMessageBox.critical(self, "Scan Error", f"An error occurred: {str(e)}")

    def show_host_details(self, host):
        try:
            os_results = self.scanner.scan(host['ip'], arguments="-O --osscan-guess -T4")

            os_info = "Unknown"
            if (host['ip'] in os_results['scan'] and 
                'osmatch' in os_results['scan'][host['ip']] and 
                os_results['scan'][host['ip']]['osmatch']):
                os_matches = os_results['scan'][host['ip']]['osmatch']
                best_match = max(os_matches, key=lambda x: int(x.get('accuracy', 0)))
                os_info = f"{best_match['name']} (Accuracy: {best_match['accuracy']}%)"

            details = (f"Host Details:\n\n"
                      f"IP Address: {host['ip']}\n"
                      f"MAC Address: {host['mac']}\n"
                      f"Operating System: {os_info}")
            
            QMessageBox.information(self, "Host Information", details)
            
        except Exception as e:
            logger.error(f"Error showing host details: {e}")
            QMessageBox.critical(self, "Error", f"Failed to get host details: {str(e)}")

    def display_scan_results(self, results):
        try:
            for host, result in results.get('scan', {}).items():
                self.textBrowser.append(f"\nScan report for {host}")
                self.textBrowser.append("-" * 50)

                status = result.get('status', {}).get('state', 'unknown')
                self.textBrowser.append(f"Host is {status}")

                if 'osmatch' in result and result['osmatch']:
                    self.textBrowser.append("\nOS Detection Results:")
                    for os_match in result['osmatch']:
                        self.textBrowser.append(f"  OS: {os_match['name']}")
                        self.textBrowser.append(f"  Accuracy: {os_match['accuracy']}%")
                        for os_class in os_match.get('osclass', []):
                            self.textBrowser.append(f"    Type: {os_class['type']}")
                            self.textBrowser.append(f"    Vendor: {os_class.get('vendor', 'Unknown')}")
                            self.textBrowser.append(f"    Family: {os_class.get('osfamily', 'Unknown')}")
                            self.textBrowser.append(f"    Generation: {os_class.get('osgen', 'Unknown')}")
                else:
                    self.textBrowser.append("\nOS Detection Results: Unable to detect OS.")

                if 'hostscript' in result:
                    self.textBrowser.append("\nHost Script Results:")
                    for script in result['hostscript']:
                        self.textBrowser.append(f"  Script: {script['id']}")
                        self.textBrowser.append(f"  Output: {script['output']}")

                for proto in ['tcp', 'udp']:
                    if proto in result:
                        self.textBrowser.append(f"\n{proto.upper()} Ports:")
                        for port, port_data in result[proto].items():
                            service = port_data.get('name', 'unknown')
                            state = port_data.get('state', 'unknown')
                            self.textBrowser.append(f"  Port {port}/{proto}\t{state}\t{service}")

                            if 'script' in port_data:
                                self.textBrowser.append(f"    Script Results:")
                                for script_name, script_output in port_data['script'].items():
                                    self.textBrowser.append(f"      {script_name}: {script_output}")
                self.textBrowser.append("")
        except Exception as e:
            logger.error(f"Error displaying scan results: {e}")
            QMessageBox.critical(self, "Display Error", f"Error displaying results: {str(e)}")

    def update_dashboard(self, results):
        try:
            self.scene.clear()
            icon_path = "./icons/icon.jpg"  
            original_pixmap = QPixmap(icon_path)
            scaled_pixmap = original_pixmap.scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation)

            x, y = 0, 0
            for host in results:
                item = CustomGraphicsItem(scaled_pixmap, host, self)
                item.setPos(x, y)
                item.setToolTip(f"IP: {host['ip']}\nMAC: {host['mac']}\nHostname: {host['hostname']}")
                self.scene.addItem(item)

                x += 70
                if x >= 700:
                    x = 0
                    y += 70

        except Exception as e:
            logger.error(f"Error updating dashboard: {e}")

    def display_discovery_results(self, results, start_time, end_time, cidr):
        try:
            self.textEdit.clear()
            self.textEdit.append(f"Starting host discovery scan at {time.strftime('%Y-%m-%d %H:%M ')}")
            self.textEdit.append(f"Scan report for network {cidr}")
            self.textEdit.append("-" * 50)

            total_hosts = len(results)
            self.textEdit.append(f"\nFound {total_hosts} active host{'s' if total_hosts > 1 else ''}:\n")

            for host_info in results:
                self.textEdit.append(f"Host: {host_info['ip']} ({host_info['hostname']})")
                self.textEdit.append(f"    MAC Address: {host_info['mac']}")
                if host_info['vendor'] != 'Unknown':
                    self.textEdit.append(f"    Vendor: {host_info['vendor']}")
                self.textEdit.append("")

            scan_time = end_time - start_time
            self.textEdit.append(f"\nHost Discovery completed in {scan_time:.2f} seconds")
            self.textEdit.append(f"Total hosts scanned: {total_hosts}")
        except Exception as e:
            logger.error(f"Error displaying results: {e}")
            QMessageBox.critical(self, "Display Error", f"Error displaying results: {str(e)}")

    def refresh_results(self):
        try:
            self.ip1.clear()
            self.ip2.clear()
            self.ip3.clear()
            self.ip4.clear()
            self.masque.clear()
            self.discovery_type.setCurrentIndex(0)
            self.textEdit.clear()
            self.scene.clear()
        except Exception as e:
            logger.error(f"Error in refresh_results: {e}")

    def export_scan_results(self):
        try:
            scan_results = self.textBrowser.toPlainText()
            discovery_results = self.textEdit.toPlainText()

            combined_results = f"Scan Results:\n{scan_results}\n\nDiscovery Results:\n{discovery_results}"

            file_name, _ = QFileDialog.getSaveFileName(self, "Save Scan Results", "", "Text Files (*.txt);;All Files (*)")
            if file_name:
                with open(file_name, 'w') as file:
                    file.write(combined_results)
                QMessageBox.information(self, "Export Successful", "Scan results have been exported successfully.")
        except Exception as e:
            logger.error(f"Error exporting scan results: {e}")
            QMessageBox.critical(self, "Export Error", f"An error occurred while exporting results: {str(e)}")

if __name__ == "__main__":
    try:
        app = QApplication(sys.argv)
        window = NetworkScannerApp()
        window.show()
        sys.exit(app.exec())
    except Exception as e:
        logger.critical(f"Critical application error: {e}")
        sys.exit(1)