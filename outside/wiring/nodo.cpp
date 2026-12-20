/*
    nodo: the factory node as wired for spike 0. Outside the seal.

    This file is the wiring round the processor, written here. The processor
    is MAME's mcs40 core, pinned and unmodified. The teleprinter on the far
    end of the line is MAME's null modem, also unmodified.

    Store   Four PROMs of 256 bytes at 000 to 3FF.
    RAM     Four 4002s on CM-RAM0: 256 main characters and 64 status
            characters, 160 bytes.
    Line    One teleprinter port, 50 baud, five bits.
            In:  the line drives TEST. TEST is 1 while the line is at space.
            Out: bit 0 of the output port of 4002 number 0. A 1 puts the
                 line to space. Reset clears the port, so the line rests
                 at mark.
    Clock   740 kHz. One machine cycle is 10.8 microseconds. One bit at
            50 baud is 1,850 machine cycles.

    The PROMs carry no checksum here. Whatever is in the sockets is run.
*/

#include "emu.h"

#include "bus/rs232/null_modem.h"
#include "bus/rs232/rs232.h"
#include "cpu/mcs40/mcs40.h"


namespace {

class nodo_state : public driver_device
{
public:
	nodo_state(const machine_config &mconfig, device_type type, const char *tag)
		: driver_device(mconfig, type, tag)
		, m_cpu(*this, "cpu")
		, m_line(*this, "line")
	{
	}

	void nodo(machine_config &config);

protected:
	virtual void machine_reset() override ATTR_COLD;

private:
	void store(address_map &map) ATTR_COLD;
	void ram_characters(address_map &map) ATTR_COLD;
	void ram_status(address_map &map) ATTR_COLD;
	void ram_ports(address_map &map) ATTR_COLD;

	void line_w(u8 data);

	required_device<i4004_cpu_device> m_cpu;
	required_device<rs232_port_device> m_line;
};


void nodo_state::store(address_map &map)
{
	map(0x000, 0x3ff).rom().region("proms", 0);
}

void nodo_state::ram_characters(address_map &map)
{
	map(0x00, 0xff).ram();
}

void nodo_state::ram_status(address_map &map)
{
	map(0x00, 0x3f).ram();
}

void nodo_state::ram_ports(address_map &map)
{
	map(0x00, 0x00).w(FUNC(nodo_state::line_w));
}

void nodo_state::line_w(u8 data)
{
	// the serial port's own sense is 1 for mark
	m_line->write_txd(BIT(~data, 0));
}

void nodo_state::machine_reset()
{
	line_w(0);
}


void line_devices(device_slot_interface &device)
{
	device.option_add("teleprinter", NULL_MODEM);
}

DEVICE_INPUT_DEFAULTS_START(teleprinter)
	DEVICE_INPUT_DEFAULTS("RS232_TXBAUD",   0x00ff, RS232_BAUD_50)
	DEVICE_INPUT_DEFAULTS("RS232_RXBAUD",   0x00ff, RS232_BAUD_50)
	DEVICE_INPUT_DEFAULTS("RS232_DATABITS", 0x00ff, RS232_DATABITS_5)
	DEVICE_INPUT_DEFAULTS("RS232_PARITY",   0x00ff, RS232_PARITY_NONE)
	DEVICE_INPUT_DEFAULTS("RS232_STOPBITS", 0x00ff, RS232_STOPBITS_1_5)
DEVICE_INPUT_DEFAULTS_END


void nodo_state::nodo(machine_config &config)
{
	I4004(config, m_cpu, 740'000);
	m_cpu->set_rom_map(&nodo_state::store);
	m_cpu->set_ram_memory_map(&nodo_state::ram_characters);
	m_cpu->set_ram_status_map(&nodo_state::ram_status);
	m_cpu->set_ram_ports_map(&nodo_state::ram_ports);

	RS232_PORT(config, m_line, line_devices, "teleprinter");
	m_line->set_option_device_input_defaults("teleprinter", DEVICE_INPUT_DEFAULTS_NAME(teleprinter));
	m_line->rxd_handler().set_inputline(m_cpu, I4004_TEST_LINE).invert();
}


INPUT_PORTS_START(nodo)
INPUT_PORTS_END


ROM_START(nodo)
	ROM_REGION(0x400, "proms", ROMREGION_ERASE00)
	ROM_LOAD("prom0.bin", 0x000, 0x100, NO_DUMP)
	ROM_LOAD("prom1.bin", 0x100, 0x100, NO_DUMP)
	ROM_LOAD("prom2.bin", 0x200, 0x100, NO_DUMP)
	ROM_LOAD("prom3.bin", 0x300, 0x100, NO_DUMP)
ROM_END

} // anonymous namespace


//    YEAR  NAME  PARENT COMPAT MACHINE INPUT CLASS       INIT        COMPANY         FULLNAME                 FLAGS
COMP( 1971, nodo, 0,     0,     nodo,   nodo, nodo_state, empty_init, "computadoras", "Factory node, spike 0", MACHINE_NO_SOUND_HW )
